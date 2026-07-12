import os

path = r'C:\Users\FIX 11\Desktop\BYD reaper\firmware_extracted\SystemSettings_decoded\smali\com\byd\systemsettings\language\view\LanguageSettings.smali'

with open(path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Helper to find line index by substring
def find_line(substr, start=0):
    for i in range(start, len(lines)):
        if substr in lines[i]:
            return i
    return -1

# 1. Insert arabicButton findViewById after enlishButton iput-object (line ~133)
enlish_iput = find_line('iput-object v0, p0, Lcom/byd/systemsettings/language/view/LanguageSettings;->enlishButton:Landroid/widget/RadioButton;')
if enlish_iput == -1:
    print('ERROR: enlishButton iput not found')
else:
    # Insert after the blank line following it
    insert_pos = enlish_iput + 2  # after iput line and blank line
    arabic_find = '''    .line 48
    iget-object v0, p0, Lcom/byd/systemsettings/language/view/LanguageSettings;->view:Landroid/view/View;

    const v1, 0x7f0800e0

    invoke-virtual {v0, v1}, Landroid/view/View;->findViewById(I)Landroid/view/View;

    move-result-object v0

    check-cast v0, Landroid/widget/RadioButton;

    iput-object v0, p0, Lcom/byd/systemsettings/language/view/LanguageSettings;->arabicButton:Landroid/widget/RadioButton;

'''
    # Note: need to renumber .line comments? apktool/smali will handle; but for readability we keep .line 48
    lines.insert(insert_pos, arabic_find)
    print(f'Inserted arabicButton findViewById at line {insert_pos + 1}')

# 2. Replace initData method body
method_start = find_line('.method public initData()V')
method_end = find_line('.end method', method_start)
if method_start == -1 or method_end == -1:
    print('ERROR: initData not found')
else:
    new_body = '''.method public initData()V
    .locals 3

    .line 96
    invoke-static {}, Ljava/util/Locale;->getDefault()Ljava/util/Locale;

    move-result-object v0

    .line 97
    new-instance v1, Ljava/lang/StringBuilder;

    invoke-direct {v1}, Ljava/lang/StringBuilder;-><init>()V

    invoke-virtual {v0}, Ljava/util/Locale;->getLanguage()Ljava/lang/String;

    move-result-object v2

    invoke-virtual {v1, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    move-result-object v1

    const-string v2, "-"

    invoke-virtual {v1, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    move-result-object v1

    invoke-virtual {v0}, Ljava/util/Locale;->getCountry()Ljava/lang/String;

    move-result-object v0

    invoke-virtual {v1, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    move-result-object v0

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    .line 98
    sget-object v1, Ljava/util/Locale;->SIMPLIFIED_CHINESE:Ljava/util/Locale;

    invoke-virtual {v1}, Ljava/util/Locale;->toLanguageTag()Ljava/lang/String;

    move-result-object v1

    invoke-virtual {v0, v1}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v1

    const/4 v2, 0x1

    if-eqz v1, :cond_0

    .line 99
    iget-object v0, p0, Lcom/byd/systemsettings/language/view/LanguageSettings;->zh_rCNButton:Landroid/widget/RadioButton;

    invoke-virtual {v0, v2}, Landroid/widget/RadioButton;->setChecked(Z)V

    goto :goto_1

    .line 100
    :cond_0
    const-string v1, "ar-SA"

    invoke-virtual {v0, v1}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v0

    if-eqz v0, :cond_1

    .line 101
    iget-object v0, p0, Lcom/byd/systemsettings/language/view/LanguageSettings;->arabicButton:Landroid/widget/RadioButton;

    invoke-virtual {v0, v2}, Landroid/widget/RadioButton;->setChecked(Z)V

    goto :goto_1

    .line 103
    :cond_1
    iget-object v0, p0, Lcom/byd/systemsettings/language/view/LanguageSettings;->enlishButton:Landroid/widget/RadioButton;

    invoke-virtual {v0, v2}, Landroid/widget/RadioButton;->setChecked(Z)V

    .line 105
    :goto_1
    iget-object v0, p0, Lcom/byd/systemsettings/language/view/LanguageSettings;->TAG:Ljava/lang/String;

    new-instance v1, Ljava/lang/StringBuilder;

    invoke-direct {v1}, Ljava/lang/StringBuilder;-><init>()V

    const-string v2, "initData zh_rCNButton is checked: "

    invoke-virtual {v1, v2}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    move-result-object v1

    iget-object v2, p0, Lcom/byd/systemsettings/language/view/LanguageSettings;->zh_rCNButton:Landroid/widget/RadioButton;

    invoke-virtual {v2}, Landroid/widget/RadioButton;->isChecked()Z

    move-result v2

    invoke-virtual {v1, v2}, Ljava/lang/StringBuilder;->append(Z)Ljava/lang/StringBuilder;

    move-result-object v1

    invoke-virtual {v1}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v1

    invoke-static {v0, v1}, Lcom/byd/systemsettings/utils/BydLog;->i(Ljava/lang/String;Ljava/lang/String;)V

    return-void
.end method
'''
    # Replace lines from method_start to method_end inclusive
    lines[method_start:method_end + 1] = [new_body]
    print(f'Replaced initData method lines {method_start + 1}-{method_end + 1}')

with open(path, 'w', encoding='utf-8', newline='') as f:
    f.writelines(lines)

print('Done patching LanguageSettings.smali')
