#test_bank.py
import unittest
from bank import BankAccount, SMSNotification


#สร้างคลาสจำลองขึ้นมาแทน SMSNotification ของจริง เพื่อให้สามารถทดสอบ BankAccount ได้โดยไม่ต้องใช้ระบบส่ง SMS จริงๆ
class StubSMSNotification(SMSNotification):
    def __init__(self):
        self.sms_sent_count = 0  # นับว่าส่งไปกี่ครั้งแล้ว

    def send_sms(self, phone_number, message):
        self.sms_sent_count += 1
        return True

class TestBankAccount(unittest.TestCase):
    
    def setUp(self):
        # ฟังก์ชันนี้จะทำงานก่อนเริ่ม Test แต่ละข้อ
        self.stub_sms = StubSMSNotification()
        self.account = BankAccount(owner="Somchai", initial_balance=1000, sms_service=self.stub_sms)

    # --- Test Cases ของการฝากเงิน (Deposit) ---
    def test_deposit_normal_case(self):
        # 1. เทสฝากเงินปกติ (Normal Case)
        new_balance = self.account.deposit(500)
        self.assertEqual(new_balance, 1500)
        self.assertEqual(self.stub_sms.sms_sent_count, 1) # เช็คว่า Stub ถูกเรียก 1 ครั้ง

    def test_deposit_negative_amount(self):
        # 2. เทสฝากเงินติดลบ (Error Case / Defect Prevention)
        with self.assertRaises(ValueError):
            self.account.deposit(-100)

    # --- Test Cases ของการถอนเงิน (Withdraw) ---
    def test_withdraw_normal_case(self):
        # 3. เทสถอนเงินปกติ (Normal Case)
        new_balance = self.account.withdraw(300)
        self.assertEqual(new_balance, 700)
        self.assertEqual(self.stub_sms.sms_sent_count, 1)

    def test_withdraw_over_balance(self):
        # 4. เทสถอนเงินเกินบัญชี (Edge Case)
        with self.assertRaises(ValueError):
            self.account.withdraw(5000)

    def test_withdraw_zero_amount(self):
        # 5. เทสถอนเงิน 0 บาท (Boundary Case)
        with self.assertRaises(ValueError):
            self.account.withdraw(0)

if __name__ == '__main__':
    unittest.main()