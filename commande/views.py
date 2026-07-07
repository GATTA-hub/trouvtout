from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.mail import EmailMessage
from django.conf import settings
from django.template.loader import render_to_string
from django.http import HttpResponse
from django.utils.timezone import localtime, now
from product.models import Product
from .models import Order, OrderItem
from .forms import CheckoutForm
from .models import SondageConfig
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from .models import ReponseSondage
# ==========================
# Pages statiques
# ==========================
def profile(request):
    return render(request, "commande/profile.html")

def about(request):
    return render(request, "commande/about.html")

def contact(request):
    return render(request, "commande/contact.html")

def livraison_retour(request):
    return render(request, "commande/livraison_retour.html")

def moyens_paiement(request):
    return render(request, "commande/moyens_paiement.html")

def product_confidence(request):
    return render(request, "commande/product_confidence.html")


# ==========================
# Checkout
# ==========================
def checkout(request):
    cart = request.session.get("cart", {})

    if not cart:
        messages.warning(request, "Votre panier est vide !")
        return redirect("product:product_list")

    if request.method == "POST":
        form = CheckoutForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.save()

            total = 0
            products_dict = {}

            for product_id, qty in cart.items():
                product = get_object_or_404(Product, id=product_id)
                subtotal = product.price * qty

                OrderItem.objects.create(
                    order=order,
                    product=product,
                    quantity=qty
                )

                total += subtotal
                products_dict[str(product.id)] = {
                    "product": product,
                    "quantity": qty,
                    "subtotal": subtotal
                }

            order.total_price = total
            order.save()

            shop_url = request.build_absolute_uri('/')

            # Email client
            try:
                client_message = render_to_string(
                    "emails/order_confirmation.html",
                    {
                        "full_name": order.full_name,
                        "order": order,
                        "products": products_dict,
                        "total": total,
                        "shop_url": shop_url
                    }
                )
                client_email = EmailMessage(
                    subject="Confirmation de votre commande",
                    body=client_message,
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    to=[order.email]
                )
                client_email.content_subtype = "html"
                client_email.send(fail_silently=True)
            except Exception:
                pass

            # Email admin
            try:
                admin_message = render_to_string(
                    "emails/new_order_admin.html",
                    {
                        "order": order,
                        "products": products_dict,
                        "total": total
                    }
                )
                admin_email = EmailMessage(
                    subject="Nouvelle commande reçue",
                    body=admin_message,
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    to=[settings.ADMIN_EMAIL]
                )
                admin_email.content_subtype = "html"
                admin_email.send(fail_silently=True)
            except Exception:
                pass

            # Réinitialiser le panier
            request.session["cart"] = {}

            return redirect("commande:checkout_success")
        else:
            messages.error(request, "Veuillez corriger les erreurs dans le formulaire.")
    else:
        form = CheckoutForm()

    return render(request, "commande/checkout.html", {"form": form})


# ==========================
# Sondage
# ==========================
def sondage(request):
    config = SondageConfig.objects.first()
    if request.method == "POST":
        ReponseSondage.objects.create(
            reponse1=request.POST.get("q1", ""),
            reponse2=request.POST.get("q2", ""),
            reponse3=request.POST.get("q3", ""),
            reponse4=request.POST.get("q4", ""),
            contact=request.POST.get("contact", ""),
            suggestion=request.POST.get("suggestion", "")
        )
        return redirect("commande:merci_sondage")
    return render(request, "commande/sondage.html", {"config": config})

def merci_sondage(request):
    return render(request, "commande/merci_sondage.html")


# ==========================
# Commandes
# ==========================
def checkout_success(request):
    try:
        order = Order.objects.latest('created_at')
    except Order.DoesNotExist:
        order = None
    return render(request, 'commande/checkout_success.html', {'order': order})

def orders_by_email(request):
    email = request.GET.get('email', '').strip()
    orders = Order.objects.filter(email__iexact=email).order_by('-created_at') if email else []
    return render(request, "commande/orders_by_email.html", {"orders": orders, "email": email})


# ==========================
# PDF ReportLab
# ==========================

def generate_invoice_pdf(request, order_id):
    order = get_object_or_404(Order, id=order_id)

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="Recu_Commande_{order.id}.pdf"'

    pdf = canvas.Canvas(response, pagesize=A4)
    width, height = A4

    # ====== Styles ======
    title_color = colors.HexColor('#28a745')      # vert
    section_color = colors.HexColor('#ff7a00')    # orange
    box_bg = colors.HexColor('#fef9f5')           # fond beige
    black = colors.black
    grey = colors.grey

    # ====== HEADER ======
    pdf.setFont("Helvetica-Bold", 22)
    pdf.setFillColor(title_color)
    pdf.drawString(50, height - 50, "Merci pour votre commande !")

    pdf.setFont("Helvetica", 12)
    pdf.setFillColor(black)
    pdf.drawString(50, height - 75, f"Bonjour Mme/M. {order.full_name}, voici votre reçu de commande.")

    # ====== Infos client (encadré) ======
    y = height - 110
    
    # Dessin du rectangle de fond pour les infos client (agrandi pour inclure la date)
    pdf.setFillColor(box_bg)
    pdf.rect(45, y - 145, 510, 140, fill=1, stroke=0) 

    pdf.setFillColor(section_color)
    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(50, y - 20, "Informations de la commande")

    pdf.setFillColor(black)
    pdf.setFont("Helvetica", 12)

    y_info = y - 45
    pdf.drawString(50, y_info, f"Nom : {order.full_name}")
    y_info -= 18
    pdf.drawString(50, y_info, f"Téléphone : {order.phone}")
    y_info -= 18
    pdf.drawString(50, y_info, f"Email : {order.email}")
    y_info -= 18
    pdf.drawString(50, y_info, f"Ville : {order.city}")
    y_info -= 18
    pdf.drawString(50, y_info, f"Paiement : {order.payment_type}")
    y_info -= 18
    
    # ✅ AJOUT DATE + HEURE (Utilisation de localtime pour être sûr de l'heure locale)
    date_commande = localtime(order.created_at).strftime("%d/%m/%Y à %H:%M")
    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(50, y_info, f"Date de commande : {date_commande}")

    # ====== Produits commandés ======
    y = y_info - 40
    
    pdf.setFillColor(section_color)
    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(50, y, "Détails des produits")

    pdf.setFont("Helvetica-Bold", 12)
    pdf.setFillColor(black)
    y_prod = y - 25
    
    # En-têtes tableau
    pdf.drawString(50, y_prod, "Produit")
    pdf.drawString(300, y_prod, "Qté")
    pdf.drawString(370, y_prod, "Prix Unit.")
    pdf.drawString(450, y_prod, "Sous-total")
    
    y_prod -= 8
    pdf.line(50, y_prod, 540, y_prod)
    y_prod -= 18

    pdf.setFont("Helvetica", 11)
    for item in order.order_items.all():
        subtotal = item.product.price * item.quantity
        pdf.drawString(50, y_prod, f"{item.product.name[:35]}") # Limite à 35 car pour éviter débordement
        pdf.drawString(300, y_prod, str(item.quantity))
        pdf.drawString(370, y_prod, f"{item.product.price:,.0f} FCFA")
        pdf.drawString(450, y_prod, f"{int(subtotal):,} FCFA")
        y_prod -= 20
        
        # Gestion nouvelle page si trop de produits
        if y_prod < 80:
            pdf.showPage()
            y_prod = height - 50
            pdf.setFont("Helvetica", 11)

    # ====== Total ======
    pdf.line(50, y_prod + 10, 540, y_prod + 10)
    pdf.setFont("Helvetica-Bold", 14)
    pdf.setFillColor(section_color)
    pdf.drawString(350, y_prod - 10, f"TOTAL : {int(order.total_price):,} FCFA")

    # ====== Footer ======
    pdf.setFont("Helvetica-Oblique", 10)
    pdf.setFillColor(grey)
    pdf.drawCentredString(width/2, 30, "Merci pour votre confiance ! Votre quincaillerie TrouveTout préférée.")

    pdf.showPage()
    pdf.save()

    return response