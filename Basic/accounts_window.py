    #================================== مكتبة الحسابات المحفوظة ====================================#

import tkinter as tk # استيراد مكتبة tkinter الأساسية
import customtkinter as ctk # استيراد مكتبة customtkinter لتحسين واجهة المستخدم
import tkinter.messagebox as messagebox # استيراد صندوق الرسائل من tkinter

    #==================================== استيراد الإعدادات والتخزين ================================#

# استيراد الأشياء المستخدمة من الملف الرئيسي أو ملف الإعدادات
from Basic.config import ( # استيراد الألوان والخطوط المستخدمة في الواجهة
    BG_MAIN, BG_FRAME, TEXT_COLOR, # ألوان الخلفية والنص
    FONT_LABEL, BTN_BLUE, BTN_BLUE_HOVER, FONT_PASSWORD, # الخطوط والألوان للأزرار
    BTN_GREY, BTN_GREY_HOVER, BTN_DELETE, BTN_DELETE_HOVER # ألوان أزرار الحذف والرمادي
) # استيراد وظائف التخزين من ملف التخزين

from Basic.storage import load_data, delete_account # استيراد وظائف تحميل وحذف البيانات

    #====================================== استيراد تأثيرات hover ====================================#

# تحمّل تأثير hover إذا كان موجودًا، وإلا نعرّف دالة فارغة آمنة
try: # استيراد تأثير hover من ملف التأثيرات
    from Basic.effects import add_hover_effect_ctk_fixed # استيراد تأثير hover
except Exception: # في حالة عدم وجود الملف أو الخطأ في الاستيراد
    def add_hover_effect_ctk_fixed(widget, hover_color, default_color): # دالة فارغة كبديل
        return None # لا تفعل شيئًا

    #====================================== تعريف نافذة الحسابات ======================================#

class AccountsWindow: # نافذة لعرض الحسابات المحفوظة
    def __init__(self, master): # النافذة الرئيسية كـ master
        # فائدة: تحميل البيانات عند إنشاء النافذة يجعل العرض دائمًا مُحدثًا
        self.data = load_data() # تحميل البيانات المحفوظة

        self.win = tk.Toplevel(master) # إنشاء نافذة جديدة
        self.win.title("Saved Accounts") # عنوان النافذة
        self.win.geometry("520x520") # حجم النافذة
        self.win.configure(bg=BG_MAIN) # خلفية النافذة

        self.build_ui() # بناء واجهة المستخدم

    def build_ui(self): # بناء واجهة المستخدم
        # فائدة: عنوان واضح يساعد المستخدم على فهم محتوى النافذة بسرعة
        title = tk.Label( # عنوان النافذة
            self.win, # النافذة الحالية
            text="Saved Accounts", # النص
            font=("Segoe UI", 18, "bold") , # الخط
            bg=BG_MAIN, # خلفية
            fg=TEXT_COLOR   # لون النص
        )   # إنشاء التسمية
        title.pack(pady=10) # تعبئة التسمية مع بعض المساحة العمودية

        # scrollable frame for results
        self.frame_results = ctk.CTkScrollableFrame( # إطار قابل للتمرير لعرض النتائج
            self.win, # النافذة الحالية
            width=500, # عرض الإطار
            height=420, # ارتفاع الإطار
            fg_color=BG_FRAME, # لون الخلفية
            corner_radius=10 # نصف قطر الزوايا
        )
        self.frame_results.pack(pady=10, padx=10, fill="both", expand=True) # تعبئة الإطار مع بعض المساحة

    #========================================== ؤ ملء الإطار بالبيانات ====================================#

        # build content into the scrollable frame
        self._populate_results() # ملء الإطار بالبيانات

        # زر إغلاق بسيط
        btn_close = ctk.CTkButton( # زر الإغلاق
            self.win, # النافذة الحالية
            text="Close", # نص الزر
            font=("Segoe UI", 15, "bold"), # خط الزر
            fg_color=BTN_BLUE, # لون الزر
            hover_color=BTN_BLUE_HOVER, # لون الزر عند المرور عليه
            command=self.win.destroy, # إغلاق النافذة عند الضغط
            width=150, #عرض الزر
            height=40, # ارتفاع الزر
            corner_radius=8 # نصف قطر الزوايا
        )
        btn_close.pack(pady=10) # تعبئة الزر مع بعض المساحة العمودية
 
        add_hover_effect_ctk_fixed(btn_close, BTN_BLUE_HOVER, BTN_BLUE) # إضافة تأثير hover للزر

    #================================= مسح إطار النتائج ================================================#

    def _clear_results(self): # مسح المحتوى الحالي في إطار النتائج
        for child in self.frame_results.winfo_children(): # الحصول على جميع العناصر الفرعية في الإطار
            child.destroy() # تدمير كل عنصر فرعي

    #=================================== ملء إطار النتائج ===============================================#

    def _populate_results(self):  # ملء إطار النتائج بالبيانات الحالية
        """Populate the scrollable frame with current data.""" # ملء الإطار القابل للتمرير بالبيانات الحالية
        self._clear_results() # مسح المحتوى الحالي
        self.data = load_data() # إعادة تحميل البيانات

    #================================= التحقق من وجود بيانات =============================================#

        if not self.data: # إذا لم تكن هناك بيانات
            lbl = ctk.CTkLabel( # إنشاء تسمية لإعلام المستخدم بعدم وجود حسابات محفوظة
                self.frame_results, # الإطار القابل للتمرير
                text="No saved accounts.", # نص التسمية
                fg_color=BG_FRAME, # خلفية التسمية
                text_color=TEXT_COLOR, # لون النص
                font=FONT_LABEL # خط التسمية
            )
            lbl.pack(pady=20) # تعبئة التسمية مع بعض المساحة العمودية
            return # الخروج من الدالة
        
    #=========================================== عرض كل حساب ==================================================#

        for idx, item in enumerate(self.data): # تكرار عبر البيانات المحفوظة
            acc = item.get("account", "N/A") # الحصول على اسم الحساب
            pwd = item.get("password", "N/A") # الحصول على كلمة المرور

            row = ctk.CTkFrame(self.frame_results, fg_color=BG_FRAME) # إنشاء إطار لكل حساب
            row.pack(fill="x", pady=6, padx=6) # تعبئة الإطار مع بعض المساحة

            # label with account and masked password (short)
            display_text = f"{idx+1}. {acc}" # نص العرض مع رقم الحساب
            lbl = ctk.CTkLabel(row, text=display_text, anchor="w", width=260, text_color=TEXT_COLOR, font=FONT_LABEL) # إنشاء تسمية لعرض اسم الحساب
            lbl.grid(row=0, column=0, sticky="w", padx=(6,12), pady=8) # وضع التسمية في الشبكة

            # Copy password button
            btn_copy = ctk.CTkButton(row, text="Copy", width=80, height=32, # زر نسخ كلمة المرور
                                     fg_color=BTN_BLUE, hover_color=BTN_BLUE_HOVER, # ألوان الزر
                                     command=lambda p=pwd: self._copy_password(p)) # نسخ كلمة المرور عند الضغط
            btn_copy.grid(row=0, column=1, padx=6) # وضع الزر في الشبكة
            add_hover_effect_ctk_fixed(btn_copy, BTN_BLUE_HOVER, BTN_BLUE) # إضافة تأثير hover للزر

            # Delete button
            btn_del = ctk.CTkButton(row, text="Delete", width=80, height=32, # زر حذف الحساب
                                    fg_color=BTN_DELETE, hover_color=BTN_DELETE_HOVER, # ألوان الزر
                                    command=lambda i=idx: self._delete_account(i)) # حذف الحساب عند الضغط
            btn_del.grid(row=0, column=2, padx=6) # وضع الزر في الشبكة
            add_hover_effect_ctk_fixed(btn_del, BTN_DELETE_HOVER, BTN_DELETE) # إضافة تأثير hover للزر

            # password label — عرض مُنسّق مع قناع افتراضي وزر Show/Hide للكلمة المرور
            mask = "".join(["\u2022" for _ in pwd]) if pwd else "—" # إنشاء قناع لكلمة المرور
            pwd_lbl = ctk.CTkLabel(row, text=f"Password: {mask}", anchor="w", # تسمية كلمة المرور
                                   text_color=BTN_BLUE, font=FONT_PASSWORD) # إعدادات التسمية
            pwd_lbl.grid(row=1, column=0, columnspan=1, sticky="w", padx=8, pady=(0,8)) # وضع التسمية في الشبكة

    #======================================= إضافة زر عرض/إخفاء لكلمة المرور ======================================#

            # show/hide button
            def make_toggle(pwd_label, real_pwd): # دالة لإنشاء وظيفة تبديل العرض/الإخفاء
                shown = {"val": False} # حالة العرض الحالية
                masked_local = "".join(["\u2022" for _ in real_pwd]) if real_pwd else "—" # قناع محلي لكلمة المرور
                def toggle(): # دالة التبديل الفعلية
                    shown["val"] = not shown["val"] # عكس حالة العرض
                    if shown["val"]: # إذا كانت الكلمة معروضة
                        pwd_label.configure(text=f"Password: {real_pwd}" ) # عرض الكلمة الحقيقية
                        btn_show.configure(text="Hide") # تغيير نص الزر إلى "إخفاء"
                    else: # إذا كانت الكلمة مخفية
                        pwd_label.configure(text=f"Password: {masked_local}") # عرض القناع
                        btn_show.configure(text="Show") # تغيير نص الزر إلى "عرض"
                return toggle # إرجاع دالة التبديل

            btn_show = ctk.CTkButton(row, text="Show", width=80, height=28, # زر عرض/إخفاء كلمة المرور
                                     fg_color=BTN_GREY, #   لون الزر
                                     hover_color=BTN_GREY_HOVER) # لون الزر عند المرور عليه
            btn_show.grid(row=1, column=1, padx=6) # وضع الزر في الشبكة
            btn_show.configure(command=make_toggle(pwd_lbl, pwd)) # تعيين وظيفة التبديل للزر
            add_hover_effect_ctk_fixed(btn_show, BTN_GREY_HOVER, BTN_GREY) # إضافة تأثير hover للزر

    #=============================================== نسخ كلمة المرور =============================================#
 
    def _copy_password(self, password): # نسخ كلمة المرور إلى الحافظة
        try: # محاولة نسخ كلمة المرور
            self.win.clipboard_clear() # مسح الحافظة
            self.win.clipboard_append(password) # إضافة كلمة المرور إلى الحافظة
            messagebox.showinfo("Copied", "Password copied to clipboard.") # إعلام المستخدم بنجاح النسخ
        except Exception: # في حالة حدوث خطأ
            messagebox.showerror("Error", "Unable to copy to clipboard.") # إعلام المستخدم بحدوث خطأ

    def _delete_account(self, index): # حذف حساب بناءً على الفهرس
        ok = messagebox.askyesno("Confirm", "Delete this account? This cannot be undone.") # تأكيد الحذف
        if not ok: # إذا لم يؤكد المستخدم الحذف
            return # الخروج من الدالة
        try: # محاولة حذف الحساب
            deleted = delete_account(index) # حذف الحساب من التخزين
            if deleted: # إذا تم الحذف بنجاح
                messagebox.showinfo("Deleted", "Account removed.") # إعلام المستخدم بنجاح الحذف
            else:
                messagebox.showwarning("Not found", "Account could not be deleted.") # إعلام المستخدم بعدم العثور على الحساب
        except Exception: # في حالة حدوث خطأ
            messagebox.showerror("Error", "Failed to delete account.") # إعلام المستخدم بحدوث خطأ
        # refresh view

    #===================================== إعادة تحميل البيانات وتحديث العرض ================================#

        self._populate_results() # إعادة ملء إطار النتائج لتحديث العرض
# نهاية الملف accounts_window.py
