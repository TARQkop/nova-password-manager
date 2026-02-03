#=================== Imports =================#

import os # مكتبة للتعامل مع نظام الملفات
import tkinter as tk # مكتبة لإنشاء واجهات المستخدم الرسومية
from tkinter import messagebox # مكتبة لعرض رسائل التنبيه
from PIL import Image, ImageTk, ImageOps # مكتبة للتعامل مع الصور
import customtkinter as ctk # مكتبة لإنشاء واجهات مستخدم رسومية مخصصة
from Basic.accounts_window import AccountsWindow # استيراد نافذة عرض الحسابات المحفوظة

#=================== Shared Modules =================#

# Import shared modules
from Basic.config import ( # استيراد الإعدادات المشتركة من ملف الإعدادات
    BG_MAIN, BG_FRAME, TEXT_COLOR, # ألوان الخلفية والنص
    FONT_LABEL, BTN_BLUE, BTN_BLUE_HOVER, # ألوان الأزرار والخطوط
    BTN_GREY, FONT_TITLE, FONT_ENTRY, ENTRY_BG, # ألوان وخطوط إضافية
)
from Basic.storage import save_data # استيراد وظائف حفظ البيانات من ملف التخزين
from Basic.effects import add_hover_effect_ctk_fixed # استيراد تأثير التحويم المخصص من ملف التأثيرات

#=================== Custom Scrollable Frame =================#

class DragScrollableFrame(ctk.CTkScrollableFrame): # إطار قابل للتمرير مع دعم السحب
    def __init__(self, master, **kwargs): # تهيئة الإطار القابل للتمرير
        super().__init__(master, **kwargs) # استدعاء المُهيئ الأساسي

        # Scrollbar size customization
        self._scrollbar.configure(width=8) # تخصيص عرض شريط التمرير

        # Wheel enter/leave
        self.bind("<Enter>", self._activate_mouse)  # تفعيل التمرير عند دخول الماوس
        self.bind("<Leave>", self._deactivate_mouse)    # تعطيل التمرير عند خروج الماوس

        # Drag scrolling
        self.bind("<ButtonPress-1>", self._start_drag)  # بدء التمرير بالسحب عند الضغط على الزر الأيسر
        self.bind("<B1-Motion>", self._drag_scroll)  # التمرير بالسحب أثناء تحريك الماوس مع الضغط على الزر الأيسر

        self._drag_start_y = 0  # موقع بداية السحب في المحور Y
        self._drag_scroll_y = 0 # موقع التمرير عند بداية السحب

#=================== Mouse Wheel Scrolling =================#

    def _activate_mouse(self, event):   # تفعيل التمرير عند دخول الماوس
        self.bind_all("<MouseWheel>", self._on_mouse_wheel) # ربط حدث عجلة الماوس بوظيفة التمرير

    def _deactivate_mouse(self, event): # تعطيل التمرير عند خروج الماوس
        self.unbind_all("<MouseWheel>") # إلغاء ربط حدث عجلة الماوس بوظيفة التمرير

    def _on_mouse_wheel(self, event): # التمرير باستخدام عجلة الماوس
        self._scroll_y(self._canvas.yview()[0] - event.delta / 2000) # تحديث موقع التمرير بناءً على حركة عجلة الماوس

    def _start_drag(self, event): # بدء التمرير بالسحب
        self._drag_start_y = event.y # حفظ موقع بداية السحب
        self._drag_scroll_y = self._canvas.yview()[0] # حفظ موقع التمرير عند بداية السحب

    def _drag_scroll(self, event): # التمرير بالسحب
        dy = (self._drag_start_y - event.y) / 500 # حساب الفرق في موقع الماوس
        self._scroll_y(self._drag_scroll_y + dy) # تحديث موقع التمرير بناءً على حركة الماوس

#=================== Main Application =================#

def on_save(): # إجراء عند الضغط على زر الحفظ
    # فائدة: يتأكد من أن الحقول ليست فارغة قبل الحفظ، يمنع إدخال بيانات غير مكتملة.
    # فائدة: يعزل منطق التخزين (`save_data`) عن واجهة المستخدم (إدخالات/رسائل).
    account_name = entry_account.get().strip() # الحصول على اسم الحساب من حقل الإدخال
    password = entry_password.get().strip() # الحصول على كلمة المرور من حقل الإدخال

    if not account_name or not password: # التحقق من أن الحقول ليست فارغة
        messagebox.showerror("Error", "Please enter account name and password.") # عرض رسالة خطأ إذا كانت الحقول فارغة
        return # إيقاف التنفيذ إذا كانت الحقول فارغة

    save_data(account_name, password) # حفظ البيانات الجديدة
    messagebox.showinfo("Saved", "Account saved successfully!") # عرض رسالة نجاح
    entry_account.delete(0, tk.END) # مسح حقل اسم الحساب
    entry_password.delete(0, tk.END) # مسح حقل كلمة المرور

#=================== GUI Setup =================#

# UI constants are imported from `config.py`
root = tk.Tk() # إنشاء النافذة الرئيسية 
root.title("Nova 🔒") # عنوان النافذة مع رمز القفل
root.configure(bg=BG_MAIN) # تعيين لون خلفية النافذة
root.state("zoomed")  # هذا يجعل النافذة تكبر لتملأ الشاشة
root.resizable(True, True)  # السماح بتغيير حجم النافذة
# فائدة: تهيئة النافذة في الأعلى تسهّل الوصول وإعادة الاستخدام داخل المشروع.
# فائدة: استخدام ثوابت من `config.py` يجعل تغيير الثيم سهلاً ومركزيًا.

#==================== Background Image =================#

bg_photo = None # صورة الخلفية الافتراضية
bg_path = os.path.join("img", "img.png") # مسار صورة الخلفية
if os.path.exists(bg_path): # التحقق من وجود صورة الخلفية
    try: # محاولة تحميل صورة الخلفية
        bg_image = Image.open(bg_path) # فتح صورة الخلفية
        # Fit the image to the window size (600x500) while preserving aspect
        bg_image = ImageOps.fit(bg_image, (root.winfo_screenwidth(), root.winfo_screenheight()), Image.LANCZOS) # ضبط حجم الصورة لتناسب النافذة مع الحفاظ على النسبة
        bg_photo = ImageTk.PhotoImage(bg_image) # تحويل الصورة إلى صيغة يمكن استخدامها في Tkinter
        bg_label = tk.Label(root, image=bg_photo, bd=0) # إنشاء تسمية لعرض الصورة
        bg_label.place(x=0, y=0, relwidth=1, relheight=1) # وضع التسمية لتغطية النافذة بأكملها
    except Exception: # في حالة حدوث خطأ أثناء تحميل الصورة
        bg_photo = None # تعيين صورة الخلفية إلى None في حالة الخطأ
# فائدة: وجود صورة خلفية يحسّن مظهر التطبيق؛ التحكم في الخطأ يضمن استمرار التشغيل بدونها.

if not bg_photo: # إذا لم يتم تحميل صورة الخلفية

    pass # استخدام لون الخلفية الصلب الافتراضي

#==================== Widgets =================#

# Main frame
frame = tk.Frame(root, bg=BG_FRAME, padx=60, pady=60, relief="flat", bd=0) # الإطار الرئيسي
frame.pack(pady=200, padx=200) # وضع الإطار في منتصف النافذة
frame.place(relx=0.5, rely=0.5, anchor="center") # توسيط الإطار في النافذة
# فائدة: تجميع عناصر الإدخال داخل `frame` يسهل التحكم في التخطيط ومظهر الواجهة.

# Title
label_title = tk.Label( # عنوان التطبيق
    frame, # عنوان التطبيق
    text="Password Manager", # عنوان التطبيق مع رمز القفل
    font=FONT_TITLE, # خط العنوان
    bg=BG_FRAME, # لون خلفية الإطار
    fg=TEXT_COLOR # لون النص 
) # وضع العنوان في الإطار
label_title.pack(pady=20) # وضع العنوان في الإطار مع بعض المسافة العمودية

# Account name
label_account = tk.Label( # تسمية اسم الحساب
    frame, # الإطار الرئيسي
    text="Account Name:", # نص التسمية
    font=FONT_LABEL, # خط التسمية
    bg=BG_FRAME, # لون خلفية الإطار
    fg=TEXT_COLOR # لون النص
) # إنشاء التسمية
label_account.pack() # وضع التسمية في الإطار
entry_account = tk.Entry( # حقل الإدخال
    frame, font=FONT_ENTRY, width=30, bd=0, relief="flat", # حقل الإدخال
    bg=ENTRY_BG, fg=TEXT_COLOR, insertbackground=TEXT_COLOR, # ألوان حقل الإدخال
)
#==================== Account Entry =================#

entry_account.pack(pady=10, ipady=6) # وضع حقل الإدخال في الإطار مع بعض المسافة العمودية والداخلية
# فائدة: تهيئة الحقول مع حشوات مناسبة تحسّن قابلية الاستخدام ووضوح الواجهة.

def on_entry_focus_in(e): # تغيير لون خلفية حقل الإدخال عند التركيز
    e.widget.configure(bg="#23282d") # تغيير لون الخلفية عند التركيز

def on_entry_focus_out(e): # إعادة لون خلفية حقل الإدخال عند فقدان التركيز
    e.widget.configure(bg=ENTRY_BG) # إعادة لون الخلفية الافتراضي

entry_account.bind("<FocusIn>", on_entry_focus_in) # ربط حدث التركيز بحقل اسم الحساب
entry_account.bind("<FocusOut>", on_entry_focus_out) # ربط حدث فقدان التركيز بحقل اسم الحساب

# Password + toggle button
label_password = tk.Label( # تسمية كلمة المرور
    frame, # الإطار الرئيسي
    text="Password:", # نص التسمية
    font=FONT_LABEL, # خط التسمية
    bg=BG_FRAME, # لون خلفية الإطار
    fg=TEXT_COLOR # لون النص
)
label_password.pack() # وضع تسمية كلمة المرور في الإطار

#==================== Password Entry and Toggle =================#

password_frame = tk.Frame(frame, bg=BG_FRAME) # إطار لحقل كلمة المرور وزر التبديل
password_frame.pack(pady=10) # تغليف حقل الإدخال وزر التبديل

entry_password = tk.Entry(  # حقل إدخال كلمة المرور
    password_frame,  # الإطار الذي يحتوي على حقل كلمة المرور
    font=FONT_ENTRY,  # خط حقل الإدخال
    width=30, # عرض حقل الإدخال
    show="*", # إخفاء النص المدخل بنجمة
    bd=0,  # إزالة الحدود الافتراضية لحقل الإدخال
    relief="flat",  # إزالة الحدود الافتراضية لحقل الإدخال
    bg=ENTRY_BG, # لون خلفية حقل الإدخال
    fg=TEXT_COLOR, # لون نص حقل الإدخال
    insertbackground=TEXT_COLOR # لون مؤشر الإدخال
)
#==================== Password Entry and Toggle =================#

entry_password.grid(row=0, column=0, ipady=6) # وضع حقل كلمة المرور في الإطار مع بعض الحشو الداخلي
entry_password.bind("<FocusIn>", on_entry_focus_in) # ربط حدث التركيز بحقل كلمة المرور
entry_password.bind("<FocusOut>", on_entry_focus_out) # ربط حدث فقدان التركيز بحقل كلمة المرور
# Toggle button functionality

#==================== Password Entry and Toggle =================#

show_password = False # حالة إظهار كلمة المرور
# فائدة: يسمح للمستخدم بمراجعة كلمة المرور قبل الحفظ دون تغيير البيانات.
def toggle_password(): # إجراء لتبديل إظهار أو إخفاء كلمة المرور
    global show_password # استخدام المتغير العالمي لحالة إظهار كلمة المرور
    show_password = not show_password # عكس حالة إظهار كلمة المرور
    if show_password: # إذا كانت كلمة المرور يجب أن تكون مرئية
        entry_password.config(show="") # إظهار النص المدخل
        btn_toggle.config(text="✖") # تغيير نص زر التبديل إلى إغلاق
    else: # إذا كانت كلمة المرور يجب أن تكون مخفية
        entry_password.config(show="*") # إخفاء النص المدخل بنجمة
        btn_toggle.config(text="◎") # إعادة تعيين نص زر التبديل إلى العين المفتوحة

#==================== Password Entry and Toggle =================#

btn_toggle = tk.Button(  # زر التبديل لإظهار أو إخفاء كلمة المرور
    password_frame, # الإطار الذي يحتوي على حقل كلمة المرور
    text="◎", # نص زر التبديل
    font=("Segoe UI", 10, "bold"), # خط زر التبديل
    bg=BTN_GREY, # لون خلفية زر التبديل
    fg="white", # لون نص زر التبديل
    width=3, # عرض زر التبديل
    relief="flat", # إزالة الحدود الافتراضية لزر التبديل
    cursor="hand2",  # تغيير مؤشر الفأرة عند المرور فوق زر التبديل
    command=toggle_password  # ربط زر التبديل بإجراء التبديل
)  # زر التبديل لإظهار أو إخفاء كلمة المرور

#==================== Password Entry and Toggle =================#

btn_toggle.grid(row=0, column=1, padx=(5,0), sticky="ns", ipadx=0, ipady=0) # وضع زر التبديل بجانب حقل كلمة المرور

#==================== button =================#

btn_save = ctk.CTkButton( # زر الحفظ
    frame,                     # الإطار الرئيسي
    text="Save",               # نص الزر
    font=("Segoe UI", 15, "bold"),  # حجم الخط ونوعه
    fg_color=BTN_BLUE,         # لون خلفية الزر
    hover_color=BTN_BLUE_HOVER, # لون الزر عند المرور
    command=on_save,           # الوظيفة عند الضغط
    width=200,                 # عرض الزر
    height=40,                 # ارتفاع الزر
    corner_radius=8            # نصف قطر زوايا الزر
)
btn_save.pack(pady=20) # وضع زر الحفظ في الإطار مع بعض المسافة العمودية

#==================== View Accounts Window =================#

btn_view = ctk.CTkButton( # زر عرض الحسابات
    frame, # الإطار الرئيسي
    text="View Accounts", # نص الزر
    font=("Segoe UI", 15, "bold"), # حجم الخط ونوعه
    fg_color=BTN_BLUE,  # لون خلفية الزر
    hover_color=BTN_BLUE_HOVER, # لون الزر عند المرور
    command=lambda: AccountsWindow(root), # فتح نافذة عرض الحسابات عند الضغط
    width=200, # عرض الزر
    height=40, # ارتفاع الزر
    corner_radius=8 # نصف قطر زوايا الزر
)
btn_view.pack(pady=10) # وضع زر عرض الحسابات في الإطار مع بعض المسافة العمودية

# فائدة: إضافة تأثير تحويم بصري يحسّن تجربة المستخدم ويعطي رد فعل عند المرور فوق الأزرار.
add_hover_effect_ctk_fixed(btn_view, BTN_BLUE_HOVER, BTN_BLUE) # إضافة تأثير تحويم مخصص لزر عرض الحسابات
add_hover_effect_ctk_fixed(btn_save, BTN_BLUE_HOVER, BTN_BLUE) # إضافة تأثير تحويم مخصص لزر الحفظ

#==================== Start the GUI loop =================#

root.mainloop() # بدء حلقة واجهة المستخدم الرسومية