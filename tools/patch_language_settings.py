import re

path = r'C:\Users\FIX 11\Desktop\BYD reaper\firmware_extracted\SystemSettings_decoded\smali\com\byd\systemsettings\language\view\LanguageSettings.smali'

with open(path, 'r', encoding='utf-8', newline='') as f:
    content = f.read()

# Ensure we use original line endings
line_ending = '\r\n' if '\r\n' in content else '\n'

# 1. Add arabicButton field
content = content.replace(
    '.field private enlishButton:Landroid/widget/RadioButton;',
    '.field private arabicButton:Landroid/widget/RadioButton;\n\n.field private enlishButton:Landroid/widget/RadioButton;'
)

# 2. Add access$300 synthetic getter for arabicButton
access300 = '''.method static synthetic access$300(Lcom/byd/systemsettings/language/view/LanguageSettings;)Landroid/widget/RadioButton;
    .locals 0

    .line 26
    iget-object p0, p0, Lcom/byd/systemsettings/language/view/LanguageSettings;->arabicButton:Landroid/widget/RadioButton;

    return-object p0
.end method

'''
content = content.replace(
    '.method static synthetic access$200(Lcom/byd/systemsettings/language/view/LanguageSettings;)Landroid/widget/RadioButton;',
    access300 + '.method static synthetic access$200(Lcom/byd/systemsettings/language/view/LanguageSettings;)Landroid/widget/RadioButton;'
)

# 3. Add findViewById for arabicButton in initLanguageDialog after enlishButton
find_arabic = '''    .line 48
    iget-object v0, p0, Lcom/byd/systemsettings/language/view/LanguageSettings;->view:Landroid/view/View;

    const v1, 0x7f0800e0

    invoke-virtual {v0, v1}, Landroid/view/View;->findViewById(I)Landroid/view/View;

    move-result-object v0

    check-cast v0, Landroid/widget/RadioButton;

    iput-object v0, p0, Lcom/byd/systemsettings/language/view/LanguageSettings;->arabicButton:Landroid/widget/RadioButton;

'''
content = content.replace(
    '    iput-object v0, p0, Lcom/byd/systemsettings/language/view/LanguageSettings;->enlishButton:Landroid/widget/RadioButton;\n\n    .line 49',
    '    iput-object v0, p0, Lcom/byd/systemsettings/language/view/LanguageSettings;->enlishButton:Landroid/widget/RadioButton;\n\n' + find_arabic + '    .line 49'
)

# 4. Update initData to check Arabic locale
old_initdata = '''    .line 98
    sget-object v1, Ljava/util/Locale;->SIMPLIFIED_CHINESE:Ljava/util/Locale;

    invoke-virtual {v1}, Ljava/util/Locale;->toLanguageTag()Ljava/lang/String;

    move-result-object v1

    invoke-virtual {v0, v1}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z

    move-result v0

    const/4 v1, 0x1

    if-eqz v0, :cond_0

    .line 99
    iget-object v0, p0, Lcom/byd/systemsettings/language/view/LanguageSettings;->zh_rCNButton:Landroid/widget/RadioButton;

    invoke-virtual {v0, v1}, Landroid/widget/RadioButton;->setChecked(Z)V

    goto :goto_0

    .line 101
    :cond_0
    iget-object v0, p0, Lcom/byd/systemsettings/language/view/LanguageSettings;->enlishButton:Landroid/widget/RadioButton;

    invoke-virtual {v0, v1}, Landroid/widget/RadioButton;->setChecked(Z)V

    .line 103
    :goto_0
'''
new_initdata = '''    .line 98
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
'''
content = content.replace(old_initdata, new_initdata)

with open(path, 'w', encoding='utf-8', newline='') as f:
    f.write(content)

print('Patched LanguageSettings.smali')
