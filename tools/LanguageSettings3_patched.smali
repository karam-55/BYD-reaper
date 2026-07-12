.class Lcom/byd/systemsettings/language/view/LanguageSettings$3;
.super Ljava/lang/Object;
.source "LanguageSettings.java"

# interfaces
.implements Landroid/content/DialogInterface$OnClickListener;


# annotations
.annotation system Ldalvik/annotation/EnclosingMethod;
    value = Lcom/byd/systemsettings/language/view/LanguageSettings;->initLanguageDialog()V
.end annotation

.annotation system Ldalvik/annotation/InnerClass;
    accessFlags = 0x0
    name = null
.end annotation


# instance fields
.field final synthetic this$0:Lcom/byd/systemsettings/language/view/LanguageSettings;


# direct methods
.method constructor <init>(Lcom/byd/systemsettings/language/view/LanguageSettings;)V
    .locals 0

    .line 54
    iput-object p1, p0, Lcom/byd/systemsettings/language/view/LanguageSettings$3;->this$0:Lcom/byd/systemsettings/language/view/LanguageSettings;

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method


# virtual methods
.method public onClick(Landroid/content/DialogInterface;I)V
    .locals 2

    .line 57
    iget-object p1, p0, Lcom/byd/systemsettings/language/view/LanguageSettings$3;->this$0:Lcom/byd/systemsettings/language/view/LanguageSettings;

    invoke-static {p1}, Lcom/byd/systemsettings/language/view/LanguageSettings;->access$000(Lcom/byd/systemsettings/language/view/LanguageSettings;)Landroid/widget/RadioButton;

    move-result-object p1

    invoke-virtual {p1}, Landroid/widget/RadioButton;->isChecked()Z

    move-result p1

    const/16 p2, 0x40f

    const/4 v0, 0x1

    if-eqz p1, :cond_0

    .line 58
    iget-object p1, p0, Lcom/byd/systemsettings/language/view/LanguageSettings$3;->this$0:Lcom/byd/systemsettings/language/view/LanguageSettings;

    iget-object p1, p1, Lcom/byd/systemsettings/language/view/LanguageSettings;->TAG:Ljava/lang/String;

    const-string v1, "onClick: zh_rCNButton.isChecked()"

    invoke-static {p1, v1}, Landroid/util/Log;->d(Ljava/lang/String;Ljava/lang/String;)I

    .line 59
    iget-object p1, p0, Lcom/byd/systemsettings/language/view/LanguageSettings$3;->this$0:Lcom/byd/systemsettings/language/view/LanguageSettings;

    invoke-static {p1}, Lcom/byd/systemsettings/language/view/LanguageSettings;->access$100(Lcom/byd/systemsettings/language/view/LanguageSettings;)Lcom/byd/systemsettings/language/presenter/ILanguagePresenter;

    move-result-object p1

    invoke-interface {p1, v0}, Lcom/byd/systemsettings/language/presenter/ILanguagePresenter;->setLanguage(I)V

    const-string p1, "zh-Hans-CN"

    .line 60
    invoke-static {p1}, Ljava/util/Locale;->forLanguageTag(Ljava/lang/String;)Ljava/util/Locale;

    move-result-object p1

    invoke-static {p1}, Lcom/android/internal/app/LocalePicker;->updateLocale(Ljava/util/Locale;)V

    const/4 p1, 0x0

    .line 61
    invoke-static {p2, p1}, Lcom/byd/systemsettings/common/datacollect/DataCollect;->sendBuffer(SI)V

    .line 63
    :cond_0
    iget-object p1, p0, Lcom/byd/systemsettings/language/view/LanguageSettings$3;->this$0:Lcom/byd/systemsettings/language/view/LanguageSettings;

    invoke-static {p1}, Lcom/byd/systemsettings/language/view/LanguageSettings;->access$200(Lcom/byd/systemsettings/language/view/LanguageSettings;)Landroid/widget/RadioButton;

    move-result-object p1

    invoke-virtual {p1}, Landroid/widget/RadioButton;->isChecked()Z

    move-result p1

    if-eqz p1, :cond_1

    .line 64
    iget-object p1, p0, Lcom/byd/systemsettings/language/view/LanguageSettings$3;->this$0:Lcom/byd/systemsettings/language/view/LanguageSettings;

    iget-object p1, p1, Lcom/byd/systemsettings/language/view/LanguageSettings;->TAG:Ljava/lang/String;

    const-string v1, "onClick: enlishButton.isChecked()"

    invoke-static {p1, v1}, Landroid/util/Log;->d(Ljava/lang/String;Ljava/lang/String;)I

    .line 65
    iget-object p1, p0, Lcom/byd/systemsettings/language/view/LanguageSettings$3;->this$0:Lcom/byd/systemsettings/language/view/LanguageSettings;

    invoke-static {p1}, Lcom/byd/systemsettings/language/view/LanguageSettings;->access$100(Lcom/byd/systemsettings/language/view/LanguageSettings;)Lcom/byd/systemsettings/language/presenter/ILanguagePresenter;

    move-result-object p1

    const/4 v1, 0x3

    invoke-interface {p1, v1}, Lcom/byd/systemsettings/language/presenter/ILanguagePresenter;->setLanguage(I)V

    .line 66
    sget-object p1, Ljava/util/Locale;->US:Ljava/util/Locale;

    invoke-static {p1}, Lcom/android/internal/app/LocalePicker;->updateLocale(Ljava/util/Locale;)V

    .line 67
    invoke-static {p2, v0}, Lcom/byd/systemsettings/common/datacollect/DataCollect;->sendBuffer(SI)V

    .line 68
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

