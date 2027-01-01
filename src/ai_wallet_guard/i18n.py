# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-5abd1eda-f8445c21
"""10-language strings for ai-wallet-guard. zh is the source language."""
import os

LANGS = ["zh", "en", "ja", "ko", "es", "fr", "de", "pt", "ru", "ar"]
_ALIASES = {"cn": "zh", "jp": "ja", "kr": "ko", "zh-cn": "zh", "zh-tw": "zh",
            "en-us": "en", "pt-br": "pt", "es-es": "es"}

STRINGS = {
 "app_desc": {"zh": "AI钱包管家：本地记录各AI工具用量与花费，预算上限、超支提醒、省钱报告",
  "en": "AI Wallet Guard: track AI tool usage and cost locally, with budgets, overspend alerts and savings reports",
  "ja": "AIウォレットガード：AIツールの使用量と費用をローカル記録、予算上限・超過アラート・節約レポート",
  "ko": "AI 지갑 가드: AI 도구 사용량과 비용을 로컬 기록, 예산 한도·초과 알림·절약 보고서",
  "es": "AI Wallet Guard: registra uso y coste de herramientas de IA localmente, con presupuestos, alertas y ahorro",
  "fr": "AI Wallet Guard : suivi local de l'usage et des coûts IA, budgets, alertes de dépassement et économies",
  "de": "AI Wallet Guard: KI-Nutzung und Kosten lokal erfassen, Budgets, Überschreitungs-Warnungen, Sparberichte",
  "pt": "AI Wallet Guard: registre uso e custo de ferramentas de IA localmente, orçamentos, alertas e economia",
  "ru": "AI Wallet Guard: локальный учёт использования и расходов на ИИ, бюджеты, предупреждения и отчёты об экономии",
  "ar": "حارس محفظة الذكاء الاصطناعي: تتبع الاستخدام والتكلفة محليًا مع الميزانيات وتنبيهات التجاوز وتقارير التوفير"},
 "recorded": {"zh": "已记录", "en": "Recorded", "ja": "記録しました", "ko": "기록됨", "es": "Registrado", "fr": "Enregistré", "de": "Erfasst", "pt": "Registrado", "ru": "Записано", "ar": "تم التسجيل"},
 "cost": {"zh": "花费", "en": "cost", "ja": "費用", "ko": "비용", "es": "coste", "fr": "coût", "de": "Kosten", "pt": "custo", "ru": "расход", "ar": "التكلفة"},
 "today": {"zh": "今日", "en": "Today", "ja": "今日", "ko": "오늘", "es": "Hoy", "fr": "Aujourd'hui", "de": "Heute", "pt": "Hoje", "ru": "Сегодня", "ar": "اليوم"},
 "this_month": {"zh": "本月", "en": "This month", "ja": "今月", "ko": "이번 달", "es": "Este mes", "fr": "Ce mois", "de": "Diesen Monat", "pt": "Este mês", "ru": "В этом месяце", "ar": "هذا الشهر"},
 "budget": {"zh": "预算", "en": "Budget", "ja": "予算", "ko": "예산", "es": "Presupuesto", "fr": "Budget", "de": "Budget", "pt": "Orçamento", "ru": "Бюджет", "ar": "الميزانية"},
 "daily": {"zh": "每日", "en": "Daily", "ja": "日次", "ko": "일일", "es": "Diario", "fr": "Quotidien", "de": "Täglich", "pt": "Diário", "ru": "Дневной", "ar": "يومي"},
 "monthly": {"zh": "每月", "en": "Monthly", "ja": "月次", "ko": "월간", "es": "Mensual", "fr": "Mensuel", "de": "Monatlich", "pt": "Mensal", "ru": "Месячный", "ar": "شهري"},
 "no_budget": {"zh": "未设置预算，用 budget 命令设置", "en": "No budget set; use the budget command", "ja": "予算未設定。budgetコマンドで設定", "ko": "예산 미설정, budget 명령 사용", "es": "Sin presupuesto; usa el comando budget", "fr": "Aucun budget ; utilisez la commande budget", "de": "Kein Budget; budget-Befehl nutzen", "pt": "Sem orçamento; use o comando budget", "ru": "Бюджет не задан; используйте команду budget", "ar": "لا ميزانية؛ استخدم أمر budget"},
 "warn_near": {"zh": "警告：已用预算的{ pct }%，接近上限", "en": "Warning: {pct}% of budget used, near the limit", "ja": "警告：予算の{pct}%を使用、上限に接近", "ko": "경고: 예산 {pct}% 사용, 한도 근접", "es": "Aviso: {pct}% del presupuesto usado", "fr": "Attention : {pct}% du budget utilisé", "de": "Warnung: {pct}% des Budgets verbraucht", "pt": "Aviso: {pct}% do orçamento usado", "ru": "Предупреждение: использовано {pct}% бюджета", "ar": "تحذير: تم استخدام {pct}% من الميزانية"},
 "over_budget": {"zh": "超支！已超过预算上限", "en": "Overspent! Budget limit exceeded", "ja": "超過！予算上限を超えました", "ko": "초과! 예산 한도를 넘었습니다", "es": "¡Excedido! Presupuesto superado", "fr": "Dépassé ! Budget dépassé", "de": "Überschritten! Budgetlimit überschritten", "pt": "Excedido! Orçamento ultrapassado", "ru": "Перерасход! Бюджет превышен", "ar": "تجاوز! تم تجاوز حد الميزانية"},
 "all_ok": {"zh": "预算内，一切正常", "en": "Within budget, all good", "ja": "予算内、正常です", "ko": "예산 내, 정상", "es": "Dentro del presupuesto", "fr": "Dans le budget, tout va bien", "de": "Innerhalb des Budgets", "pt": "Dentro do orçamento", "ru": "В пределах бюджета", "ar": "ضمن الميزانية"},
 "by_tool": {"zh": "按工具", "en": "By tool", "ja": "ツール別", "ko": "도구별", "es": "Por herramienta", "fr": "Par outil", "de": "Nach Tool", "pt": "Por ferramenta", "ru": "По инструментам", "ar": "حسب الأداة"},
 "by_model": {"zh": "按模型", "en": "By model", "ja": "モデル別", "ko": "모델별", "es": "Por modelo", "fr": "Par modèle", "de": "Nach Modell", "pt": "Por modelo", "ru": "По моделям", "ar": "حسب النموذج"},
 "total": {"zh": "合计", "en": "Total", "ja": "合計", "ko": "합계", "es": "Total", "fr": "Total", "de": "Gesamt", "pt": "Total", "ru": "Итого", "ar": "المجموع"},
 "savings": {"zh": "省钱报告", "en": "Savings report", "ja": "節約レポート", "ko": "절약 보고서", "es": "Informe de ahorro", "fr": "Rapport d'économies", "de": "Sparbericht", "pt": "Relatório de economia", "ru": "Отчёт об экономии", "ar": "تقرير التوفير"},
 "saved_vs_premium": {"zh": "相比全程用最贵模型，你省了", "en": "Versus using the priciest model for everything, you saved", "ja": "最上位モデル一択と比べて節約", "ko": "가장 비싼 모델만 썼을 때 대비 절약", "es": "Frente a usar solo el modelo más caro, ahorraste", "fr": "Par rapport au modèle le plus cher, vous avez économisé", "de": "Gegenüber dem teuersten Modell gespart", "pt": "Contra usar só o modelo mais caro, você economizou", "ru": "По сравнению с самой дорогой моделью вы сэкономили", "ar": "مقارنة باستخدام أغلى نموذج، وفّرت"},
 "unused_sub": {"zh": "闲置订阅（本月没用，建议取消）", "en": "Unused subscriptions (consider cancelling)", "ja": "未使用サブスク（解約検討）", "ko": "미사용 구독 (해지 고려)", "es": "Suscripciones sin uso (considera cancelar)", "fr": "Abonnements inutilisés (à résilier ?)", "de": "Ungenutzte Abos (Kündigung erwägen)", "pt": "Assinaturas sem uso (considere cancelar)", "ru": "Неиспользуемые подписки (стоит отменить)", "ar": "اشتراكات غير مستخدمة (فكّر في الإلغاء)"},
 "tip_cheap": {"zh": "小提示：简单任务（翻译/摘要/短问答）用便宜或本地模型，能再省一大截", "en": "Tip: use cheap or local models for simple tasks (translation/summary/short Q&A)", "ja": "ヒント：簡単な作業は安価・ローカルモデルで", "ko": "팁: 간단한 작업은 저렴/로컬 모델 사용", "es": "Consejo: usa modelos baratos o locales para tareas simples", "fr": "Astuce : modèles bon marché ou locaux pour les tâches simples", "de": "Tipp: günstige oder lokale Modelle für einfache Aufgaben", "pt": "Dica: modelos baratos ou locais para tarefas simples", "ru": "Совет: дешёвые или локальные модели для простых задач", "ar": "نصيحة: نماذج رخيصة أو محلية للمهام البسيطة"},
 "unknown_model": {"zh": "价目表里没有这个模型，请用 --cost 直接记金额，或 prices set 添加", "en": "Model not in price table; use --cost or prices set", "ja": "価格表にないモデル。--costかprices setを", "ko": "가격표에 없는 모델, --cost 또는 prices set 사용", "es": "Modelo no está en la tabla; usa --cost o prices set", "fr": "Modèle absent des prix ; --cost ou prices set", "de": "Modell nicht in Preistabelle; --cost oder prices set", "pt": "Modelo fora da tabela; use --cost ou prices set", "ru": "Модели нет в прайсе; используйте --cost или prices set", "ar": "النموذج غير موجود؛ استخدم --cost أو prices set"},
 "prices_note": {"zh": "内置价目为示例估算（美元/百万token），请按厂商官网核对后用 prices set 修改", "en": "Built-in prices are examples (USD per 1M tokens); verify with vendors and edit via prices set", "ja": "内蔵価格は例（USD/100万トークン）。公式で確認しprices setで修正", "ko": "내장 가격은 예시(USD/100만 토큰), 공식 확인 후 prices set 수정", "es": "Precios de ejemplo (USD/1M tokens); verifica y edita con prices set", "fr": "Prix d'exemple (USD/1M tokens) ; vérifiez et modifiez via prices set", "de": "Beispielpreise (USD/1M Token); prüfen und per prices set ändern", "pt": "Preços de exemplo (USD/1M tokens); verifique e edite com prices set", "ru": "Цены-примеры (USD/1M токенов); сверьтесь и правьте через prices set", "ar": "الأسعار أمثلة (دولار/مليون رمز)؛ تحقق وعدّل عبر prices set"},
 "no_data": {"zh": "暂无记录，先用 add 记一笔", "en": "No records yet; add one with add", "ja": "記録なし。addで追加", "ko": "기록 없음, add로 추가", "es": "Sin registros; añade con add", "fr": "Aucun enregistrement ; ajoutez avec add", "de": "Keine Einträge; mit add hinzufügen", "pt": "Sem registros; adicione com add", "ru": "Нет записей; добавьте через add", "ar": "لا سجلات؛ أضف عبر add"},
}


def normalize_lang(value):
    if not value:
        return None
    v = value.strip().lower().replace("_", "-").split(".")[0]
    if v in LANGS:
        return v
    if v in _ALIASES:
        return _ALIASES[v]
    head = v.split("-")[0]
    return head if head in LANGS else None


def detect_lang(explicit=None):
    return (normalize_lang(explicit)
            or normalize_lang(os.environ.get("AI_WALLET_GUARD_LANG"))
            or normalize_lang(os.environ.get("LANG"))
            or "zh")


def t(lang, key, **kw):
    s = STRINGS.get(key, {}).get(lang) or STRINGS.get(key, {}).get("zh", key)
    for k, v in kw.items():
        s = s.replace("{ " + k + " }", str(v)).replace("{" + k + "}", str(v))
    return s

# 应用名随语言切换：与 LANGS 同序。
APP_NAMES = (
    "AI钱包管家",
    "AI Wallet Guard",
    "AI財布管理",
    "AI 지갑 관리자",
    "Gestor de cartera IA",
    "Gestionnaire de portefeuille IA",
    "KI-Geldbeutel-Manager",
    "Gerente de carteira IA",
    "Менеджер кошелька ИИ",
    "مدير محفظة الذكاء الاصطناعي",
)


def app_name(lang=None):
    """按语言返回应用名；未知/空语言回退中文名，不抛错。"""
    if lang:
        key = str(lang).strip().lower().replace("_", "-")
        for index, code in enumerate(LANGS):
            if key == code.lower():
                return APP_NAMES[index]
        base = key.split("-")[0]
        if base == "zh":
            return APP_NAMES[0]
        for index, code in enumerate(LANGS):
            if base == code.lower().split("-")[0]:
                return APP_NAMES[index]
    return APP_NAMES[0]
