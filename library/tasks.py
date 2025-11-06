from celery import shared_task
from .models import Loan
from django.core.mail import send_mail
from django.conf import settings
from django.utils import timezone
from datetime import timedelta
@shared_task
def send_loan_notification(loan_id):
    try:
        loan = Loan.objects.get(id=loan_id)
        member_email = loan.member.user.email
        book_title = loan.book.title
        send_mail(
            subject='Book Loaned Successfully',
            message=f'Hello {loan.member.user.username},\n\nYou have successfully loaned "{book_title}".\nPlease return it by the due date.',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[member_email],
            fail_silently=False,
        )
    except Loan.DoesNotExist:
        pass

@shared_task
def check_overdue_loans():
    all_loans = Loan.objects.select_related("member","book").filter(is_returned=False)
    today = timezone.now().date()
    for loan in all_loans:
        if today > loan.due_date:
            member_email = loan.member.user.email
            send_mail(
                subject='Book Loaned Successfully',
                message=f'Hello {loan.member.user.username},\n\nYou have an overdue book "{loan.book.title}".\nKindly return.',
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[member_email],
                fail_silently=False,
            )




