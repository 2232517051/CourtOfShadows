default karl_monthly_income = 200
default karl_advance_paid = False
default karl_first_payment_received = False
default karl_balance_due = 0
default karl_buyer_identity_known = False

init python:
    def sign_karl_contract(commercial_training=False):
        store.merchant_deal = True
        store.karl_monthly_income = 225 if commercial_training else 200
        if not store.karl_advance_paid:
            modify_gold(50)
            store.karl_advance_paid = True

    def settle_karl_first_month():
        if not store.merchant_deal or store.karl_first_payment_received:
            return False
        store.karl_balance_due = max(0, store.karl_monthly_income - (50 if store.karl_advance_paid else 0))
        modify_gold(store.karl_balance_due)
        store.karl_first_payment_received = True
        return True
