from flask import Blueprint, request, jsonify
from flask_login import login_required
from database import db, get_id
import datetime

payment_bp = Blueprint('payment', __name__)

@payment_bp.route('/create-order', methods=['POST'])
@login_required
def create_order():
    data = request.json
    booking_id = int(data.get('booking_id'))
    amount = float(data.get('amount'))

    # Generate a single unique payment ID
    payment_id = get_id('payments')
    order_id = f"dummy_order_{payment_id}"

    db['payments'].append({
        'id': payment_id,
        'booking_id': booking_id,
        'razorpay_order_id': order_id,
        'amount': amount,
        'status': 'Pending'
    })

    return jsonify({
        'order_id': order_id,
        'amount': int(amount * 100),
        'currency': 'INR',
        'key_id': 'dummy_key'
    })

@payment_bp.route('/verify', methods=['POST'])
@login_required
def verify_payment():
    data = request.json
    razorpay_order_id = data.get('razorpay_order_id')
    booking_id = int(data.get('booking_id'))

    # Dummy logic: approve it and mark payment as Paid
    payment = next((p for p in db['payments'] if p['razorpay_order_id'] == razorpay_order_id), None)
    if payment:
        payment['status'] = 'Paid'
        payment['paid_at'] = datetime.datetime.now()

    booking = next((b for b in db['bookings'] if b['id'] == booking_id), None)
    if booking:
        booking['status'] = 'Active'

    return jsonify({'success': True, 'message': 'Payment successful (Dummy)'})
