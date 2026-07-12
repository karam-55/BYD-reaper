import os

src = r'C:\Users\FIX 11\Desktop\BYD reaper\tools\LanguageSettings3_copy.smali'
dst = r'C:\Users\FIX 11\Desktop\BYD reaper\tools\LanguageSettings3_patched.smali'

with open(src, 'r', encoding='utf-8') as f:
    content = f.read()

# Add arabicButton check after enlishButton check block, before finish.
# We replace the :cond_1 label and finish block.
old_block = '''    .line 70
    :cond_1
    iget-object p1, p0, Lcom/byd/systemsettings/language/view/LanguageSettings$3;->this$0:Lcom/byd/systemsettings/language/view/LanguageSettings;

    invoke-virtual {p1}, Lcom/byd/systemsettings/language/view/LanguageSettings;->finish()V

    return-void
.end method
'''

new_block = '''    .line 68
    :cond_1
    iget-object p1, p0, Lcom/byd/systemsettings/language/view/LanguageSettings$3;->this$0:Lcom/byd/systemsettings/language/view/LanguageSettings;

    invoke-static {p1}, Lcom/byd/systemsettings/language/view/LanguageSettings;->access$300(Lcom/byd/systemsettings/language/view/LanguageSettings;)Landroid/widget/RadioButton;

    move-result-object p1

    invoke-virtual {p1}, Landroid/widget/RadioButton;->isChecked()Z

    move-result p1

    if-eqz p1, :cond_2

    .line 69
    iget-object p1, p0, Lcom/byd/systemsettings/language/view/LanguageSettings$3;->this$0:Lcom/byd/systemsettings/language/view/LanguageSettings;

    iget-object p1, p1, Lcom/byd/systemsettings/language/view/LanguageSettings;->TAG:Ljava/lang/String;

    const-string v1, "onClick: arabicButton.isChecked()"

    invoke-static {p1, v1}, Landroid/util/Log;->d(Ljava/lang/String;Ljava/lang/String;)I

    .line 70
    iget-object p1, p0, Lcom/byd/systemsettings/language/view/LanguageSettings$3;->this$0:Lcom/byd/systemsettings/language/view/LanguageSettings;

    invoke-static {p1}, Lcom/byd/systemsettings/language/view/LanguageSettings;->access$100(Lcom/byd/systemsettings/language/view/LanguageSettings;)Lcom/byd/systemsettings/language/presenter/ILanguagePresenter;

    move-result-object p1

    const/4 v1, 0x4

    invoke-interface {p1, v1}, Lcom/byd/systemsettings/language/presenter/ILanguagePresenter;->setLanguage(I)V

    const-string p1, "ar-SA"

    .line 71
    invoke-static {p1}, Ljava/util/Locale;->forLanguageTag(Ljava/lang/String;)Ljava/util/Locale;

    move-result-object p1

    invoke-static {p1}, Lcom/android/internal/app/LocalePicker;->updateLocale(Ljava/util/Locale;)V

    .line 72
    invoke-static {p2, v1}, Lcom/byd/systemsettings/common/datacollect/DataCollect;->sendBuffer(SI)V

    .line 74
    :cond_2
    iget-object p1, p0, Lcom/byd/systemsettings/language/view/LanguageSettings$3;->this$0:Lcom/byd/systemsettings/language/view/LanguageSettings;

    invoke-virtual {p1}, Lcom/byd/systemsettings/language/view/LanguageSettings;->finish()V

    return-void
.end method
'''

if old_block not in content:
    print('ERROR: old_block not found')
else:
    content = content.replace(old_block, new_block)
    with open(dst, 'w', encoding='utf-8') as f:
        f.write(content)
    print('Patched LanguageSettings$3 ->', dst)
