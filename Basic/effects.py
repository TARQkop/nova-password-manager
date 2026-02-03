# فائدة: تأثير تحويم مخصص لأزرار CTk مع محاولة تغيير اللون والتكبير.
# فائدة: هذا يتجاوز بعض القيود في تأثير التحويم المدمج لـ CTkButton.
# فايدت هاذي القطعه Hover

#========================== استيراد المكتبات اللازمة =========================#

def add_hover_effect_ctk_fixed(widget, color_hover, color_normal, zoom=1.05): # تأثير تحويم مخصص لأزرار CTk مع محاولة تغيير اللون والتكبير
    """Hover effect for CTkButton: change color and (attempt) zoom without using built-in hover_color.
    This is a best-effort visual tweak; CTk geometry may not update perfectly for all themes.
    """ # تأثير تحويم لأزرار CTk: تغيير اللون ومحاولة التكبير بدون استخدام اللون المدمج للتحويم.
    # فائدة: هذا تعديل بصري بأفضل جهد؛ قد لا يتم تحديث هندسة CTk بشكل مثالي لجميع السمات.

    widget.update_idletasks() # تحديث المهام المعلقة لضمان دقة الأبعاد
    try: # الحصول على الأبعاد الأصلية
        original_width = widget.winfo_width() # الحصول على العرض الأصلي
        original_height = widget.winfo_height() # الحصول على الارتفاع الأصلي
    except Exception: # إذا لم تتوفر الأبعاد بعد، نتجنب رفع استثناء ونستمر بدون التكبير
        # فائدة: إذا لم تتوفر الأبعاد بعد، نتجنب رفع استثناء ونستمر بدون التكبير

        original_width = None # العرض الأصلي غير متوفر
        original_height = None # الارتفاع الأصلي غير متوفر

#========================== تغير احجام ولموئشرات ==========================#

    def on_enter(e): # عند دخول المؤشر
        try: # تغيير اللون وحجم الزر
            widget.configure(fg_color=color_hover) # تغيير لون الزر عند التحويم
            if original_width and original_height: # إذا كانت الأبعاد الأصلية متوفرة
                widget.configure(width=int(original_width * zoom), height=int(original_height * zoom)) # محاولة تغيير الحجم
        except Exception: # تجاهل أي خطأ مرتبط بتغيير الحجم للحفاظ على استقرار الواجهة
            # فائدة: تجاهل أي خطأ مرتبط بتغيير الحجم للحفاظ على استقرار الواجهة
            pass # تجاهل الخطأ

#========================== تعريف وظائف الأحداث ==========================#

    def on_leave(e): # عند خروج المؤشر
        try: # إعادة اللون والحجم الأصليين
            widget.configure(fg_color=color_normal) # إعادة لون الزر الأصلي
            if original_width and original_height: # إذا كانت الأبعاد الأصلية متوفرة
                widget.configure(width=original_width, height=original_height) # إعادة الحجم الأصلي
        except Exception: # تجاهل أي خطأ مرتبط بتغيير الحجم للحفاظ على استقرار الواجهة
            # فائدة: إعادة التطبيق إلى الحالة الأصلية إن أمكن؛ وإلا تجاهل الأخطاء بهدوء
            pass # تجاهل الخطأ

    widget.bind("<Enter>", on_enter) # ربط حدث دخول المؤشر
    widget.bind("<Leave>", on_leave) # ربط حدث خروج المؤشر
