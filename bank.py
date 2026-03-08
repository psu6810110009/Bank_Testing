#bank.py

class SMSNotification:
    """คลาสสมมติสำหรับส่ง SMS แจ้งเตือน (ระบบภายนอก)"""
    def send_sms(self, phone_number, message):
        print(f"กำลังส่ง SMS ไปที่ {phone_number}: {message}")
        return True

class BankAccount:
    def __init__(self, owner, initial_balance=0, sms_service=None):
        self.owner = owner
        self.balance = initial_balance
        self.sms_service = sms_service  #รับ Service สำหรับส่ง SMS เข้ามา

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("จำนวนเงินฝากต้องมากกว่า 0 บาท")
        
        self.balance += amount
        
        #ถ้ามีระบบส่ง SMS ให้ส่งข้อความแจ้งเตือน
        if self.sms_service:
            self.sms_service.send_sms("080-123-4567", f"มีเงินฝากเข้า {amount} บาท")
            
        return self.balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("จำนวนเงินถอนต้องมากกว่า 0 บาท")
        if amount > self.balance:
            raise ValueError("ยอดเงินในบัญชีไม่เพียงพอ")
            
        self.balance -= amount
        
        #ถ้ามีระบบส่ง SMS ให้ส่งข้อความแจ้งเตือน
        if self.sms_service:
            self.sms_service.send_sms("080-123-4567", f"มีการถอนเงิน {amount} บาท")
            
        return self.balance