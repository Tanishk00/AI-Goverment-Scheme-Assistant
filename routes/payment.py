from fastapi import APIRouter
from database import SessionLocal
from models import User, Payment
from services.payment_service import get_upi_details
from services.email_service import send_payment_email
from services.payment_service import get_upi_details

router = APIRouter()

@router.post("/payment-intent")
def payment_intent(email: str):
    db = SessionLocal()

    user = db.query(User).filter(User.email == email).first()
    if not user:
        return {"error": "User not found"}

    # link = generate_payment_link()

    # payment = Payment(
    #     user_id=user.id,
    #     email=email,
    #     payment_link=link,
    #     status="PENDING"
    # )

    upi= get_upi_details()
    payment=Payment(
        user_id=user.id,
        email=email,
        payment_link=upi["upi_id"],   # yahin UPI ID store
        status="PENDING"


    )



    db.add(payment)
    db.commit()
    db.refresh(payment)

    send_payment_email(email, upi["upi_id"],upi["amount"])

    return {"msg":"UPI details sent to email",
            "payment_id":payment.id}


@router.post("/payment-success")
def payment_success(payment_id: int):
    db=SessionLocal()
    payment = db.query(Payment).filter(Payment.id == payment_id).first()
    if not payment:
        return{"error":"Invalid payment ID"}
    payment.status = "SUCCESS"

    user = db.query(User).filter(User.id == payment.user_id).first()
    user.role = "PREMIUM"
    

    db.commit()
    return {"msg": "User upgraded to PREMIUM"}
