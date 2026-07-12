path = r'C:\Users\FIX 11\Desktop\BYD reaper\firmware_extracted\SystemSettings_decoded\smali\com\byd\systemsettings\language\view\LanguageSettings.smali'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()
print('arabicButton field:', 'arabicButton' in content)
print('access300:', 'access$300' in content)
print('0x7f0800e0:', '0x7f0800e0' in content)
print('ar-SA:', 'ar-SA' in content)
print('cond_1:', 'cond_1' in content)

# Show relevant sections
for i, line in enumerate(content.split('\n')):
    if 'arabicButton' in line or 'access$300' in line or 'ar-SA' in line or 'cond_1' in line or 'cond_0' in line:
        print(i, line)
