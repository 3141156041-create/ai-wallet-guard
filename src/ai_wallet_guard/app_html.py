# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-5abd1eda-f8445c21
"""Clean minimal window page for the local AI wallet guard.

White, quiet, lots of whitespace: light sidebar, hairline separators,
rounded app icon and pill buttons. Same visual language as our other apps.
``__UI_JSON__`` / ``__ICON_SVG__`` are replaced at render time.
"""

_KEYS = ['title', 'sub', 'nav_overview', 'nav_add', 'nav_budget', 'today', 'this_month', 'entries_n', 'by_tool', 'by_model', 'savings', 'saved_vs', 'unused_subs', 'recent', 'no_data', 'no_ledger', 'create_ledger', 'ledger_ready', 'report_btn', 'check_btn', 'all_ok', 'no_budget', 'over', 'warn', 'daily', 'monthly', 'save_budget', 'budget_saved', 'tool', 'model', 'in_tokens', 'out_tokens', 'cost_opt', 'note', 'add_btn', 'added', 'unknown_model', 'privacy', 'check_update', 'up_to_date', 'new_version', 'download_update', 'updating', 'version_label', 'failed', 'refresh', 'checks_head', 'quick_head', 'created']
_ROWS = {
 'zh-CN': ["AI钱包管家", '本机账本 · 预算守门 · 省钱报告', '概览', '记一笔', '预算', '今日花费', '本月花费', '{n} 笔记录', '按工具', '按模型', '省钱报告', '相比全程用最贵模型，你省了', '闲置订阅（本月没用，建议取消）', '最近记录', '本月暂无记录，点「记一笔」开始', '还没有账本。点下面按钮在本机创建，数据只存这台电脑。', '一键创建账本', '账本已加载', '一键看本月报告', '一键预算检查', '预算内，一切正常', '还没设预算，去「预算」页设置', '已超支', '接近上限', '每日预算（元）', '每月预算（元）', '保存预算', '预算已保存', '工具', '模型', '输入 token', '输出 token', '金额（元，可选，填了优先）', '备注', '一键记账', '已记录', '价目表里没有这个模型：请填金额，或换一个已知模型', '账本只存本机，不上传', '检查软件更新', '已是最新版', '有新版', '下载新版', '正在更新…', '版本', '操作失败，请重试', '刷新', '预算检查', '快捷操作', '账本已创建'],
 'en': ["AI Wallet Guard", 'Local ledger · budget guard · savings report', 'Overview', 'Add entry', 'Budget', 'Spent today', 'Spent this month', '{n} entries', 'By tool', 'By model', 'Savings report', 'Versus using the priciest model for everything, you saved', 'Unused subscriptions (consider cancelling)', 'Recent entries', 'Nothing this month yet — tap Add entry', 'No ledger yet. Create one on this computer; data stays here.', 'Create ledger in one click', 'Ledger loaded', "This month's report", 'Check budgets', 'Within budget, all good', 'No budget set — set one on the Budget page', 'Over budget', 'Near the limit', 'Daily budget (CNY)', 'Monthly budget (CNY)', 'Save budget', 'Budget saved', 'Tool', 'Model', 'Input tokens', 'Output tokens', 'Amount (CNY, optional, wins if filled)', 'Note', 'Add in one click', 'Recorded', 'Model not in the price table: enter an amount or pick a known model', 'Ledger stays on this computer; nothing uploaded', 'Check for updates', 'Already up to date', 'New version', 'Download update', 'Updating…', 'Version', 'Something failed — please retry', 'Refresh', 'Budget check', 'Quick actions', 'Ledger created'],
 'ja': ["AI財布管理", 'ローカル帳簿 · 予算ガード · 節約レポート', '概要', '記録する', '予算', '今日の支出', '今月の支出', '{n} 件', 'ツール別', 'モデル別', '節約レポート', '最上位モデル一択と比べて節約', '未使用サブスク（解約検討）', '最近の記録', '今月はまだ記録なし。「記録する」から', '帳簿がまだありません。このPCに作成します。', 'ワンクリックで帳簿作成', '帳簿を読み込み済み', '今月のレポート', '予算チェック', '予算内、正常です', '予算未設定。「予算」ページで設定', '予算超過', '上限に接近', '日次予算（元）', '月次予算（元）', '予算を保存', '予算を保存しました', 'ツール', 'モデル', '入力トークン', '出力トークン', '金額（元、任意、入力優先）', 'メモ', 'ワンクリック記録', '記録しました', '価格表にないモデル：金額を入れるか既知モデルを選んでください', '帳簿はこのPCのみ、アップロードなし', 'ソフトウェア更新を確認', '最新版です', '新バージョン', '新版をダウンロード', '更新中…', 'バージョン', '失敗しました。再試行してください', '更新', '予算チェック', 'クイック操作', '帳簿を作成しました'],
 'ko': ["AI 지갑 관리자", '로컬 장부 · 예산 가드 · 절약 보고서', '개요', '기록하기', '예산', '오늘 지출', '이번 달 지출', '{n}건', '도구별', '모델별', '절약 보고서', '가장 비싼 모델만 썼을 때 대비 절약', '미사용 구독(해지 고려)', '최근 기록', '이번 달 기록 없음. 기록하기를 누르세요', '아직 장부가 없습니다. 이 컴퓨터에 만듭니다.', '원클릭 장부 만들기', '장부 불러옴', '이번 달 보고서', '예산 점검', '예산 내, 정상', '예산 미설정 — 예산 페이지에서 설정', '예산 초과', '한도 근접', '일일 예산(위안)', '월간 예산(위안)', '예산 저장', '예산 저장됨', '도구', '모델', '입력 토큰', '출력 토큰', '금액(위안, 선택, 입력 우선)', '메모', '원클릭 기록', '기록됨', '가격표에 없는 모델: 금액을 입력하거나 아는 모델 선택', '장부는 이 컴퓨터에만, 업로드 없음', '소프트웨어 업데이트 확인', '최신 버전입니다', '새 버전', '새 버전 다운로드', '업데이트 중…', '버전', '실패했습니다. 다시 시도하세요', '새로고침', '예산 점검', '빠른 작업', '장부 생성됨'],
 'es': ["Gestor de cartera IA", 'Libro local · control de presupuesto · ahorro', 'Resumen', 'Añadir', 'Presupuesto', 'Gasto de hoy', 'Gasto del mes', '{n} registros', 'Por herramienta', 'Por modelo', 'Informe de ahorro', 'Frente a usar solo el modelo más caro, ahorraste', 'Suscripciones sin uso (considera cancelar)', 'Registros recientes', 'Nada este mes aún: pulsa Añadir', 'Aún no hay libro. Créalo en este equipo; los datos quedan aquí.', 'Crear libro en un clic', 'Libro cargado', 'Informe del mes', 'Revisar presupuestos', 'Dentro del presupuesto', 'Sin presupuesto: ajústalo en Presupuesto', 'Presupuesto superado', 'Cerca del límite', 'Presupuesto diario (CNY)', 'Presupuesto mensual (CNY)', 'Guardar presupuesto', 'Presupuesto guardado', 'Herramienta', 'Modelo', 'Tokens de entrada', 'Tokens de salida', 'Importe (CNY, opcional, manda si se rellena)', 'Nota', 'Añadir en un clic', 'Registrado', 'Modelo fuera de la tabla: introduce un importe o elige uno conocido', 'El libro queda en este equipo; nada se sube', 'Buscar actualizaciones', 'Ya está actualizado', 'Nueva versión', 'Descargar actualización', 'Actualizando…', 'Versión', 'Algo falló — inténtalo de nuevo', 'Actualizar', 'Revisión de presupuesto', 'Acciones rápidas', 'Libro creado'],
 'fr': ["Gestionnaire de portefeuille IA", 'Registre local · garde-budget · économies', 'Aperçu', 'Ajouter', 'Budget', 'Dépenses du jour', 'Dépenses du mois', '{n} entrées', 'Par outil', 'Par modèle', "Rapport d'économies", 'Par rapport au modèle le plus cher, vous avez économisé', 'Abonnements inutilisés (à résilier ?)', 'Entrées récentes', 'Rien ce mois-ci — touchez Ajouter', 'Pas encore de registre. Créez-en un sur cet ordinateur.', 'Créer le registre en un clic', 'Registre chargé', 'Rapport du mois', 'Vérifier les budgets', 'Dans le budget, tout va bien', 'Aucun budget — réglez-le dans Budget', 'Budget dépassé', 'Près de la limite', 'Budget quotidien (CNY)', 'Budget mensuel (CNY)', 'Enregistrer le budget', 'Budget enregistré', 'Outil', 'Modèle', "Tokens d'entrée", 'Tokens de sortie', 'Montant (CNY, optionnel, prioritaire)', 'Note', 'Ajouter en un clic', 'Enregistré', 'Modèle absent des prix : saisissez un montant ou choisissez un modèle connu', "Le registre reste sur cet ordinateur ; rien n'est envoyé", 'Rechercher des mises à jour', 'Déjà à jour', 'Nouvelle version', 'Télécharger la mise à jour', 'Mise à jour…', 'Version', 'Échec — réessayez', 'Actualiser', 'Contrôle du budget', 'Actions rapides', 'Registre créé'],
 'de': ["KI-Geldbeutel-Manager", 'Lokales Buch · Budget-Wächter · Sparbericht', 'Übersicht', 'Eintragen', 'Budget', 'Heute ausgegeben', 'Diesen Monat ausgegeben', '{n} Einträge', 'Nach Tool', 'Nach Modell', 'Sparbericht', 'Gegenüber dem teuersten Modell gespart', 'Ungenutzte Abos (Kündigung erwägen)', 'Letzte Einträge', 'Diesen Monat noch nichts — Eintragen tippen', 'Noch kein Buch. Auf diesem Rechner erstellen; Daten bleiben hier.', 'Buch per Klick erstellen', 'Buch geladen', 'Monatsbericht', 'Budgets prüfen', 'Innerhalb des Budgets', 'Kein Budget — auf der Budget-Seite setzen', 'Budget überschritten', 'Nahe am Limit', 'Tagesbudget (CNY)', 'Monatsbudget (CNY)', 'Budget speichern', 'Budget gespeichert', 'Tool', 'Modell', 'Input-Token', 'Output-Token', 'Betrag (CNY, optional, hat Vorrang)', 'Notiz', 'Per Klick eintragen', 'Erfasst', 'Modell nicht in der Preistabelle: Betrag eingeben oder bekanntes Modell wählen', 'Das Buch bleibt auf diesem Rechner; nichts wird hochgeladen', 'Nach Updates suchen', 'Bereits aktuell', 'Neue Version', 'Update herunterladen', 'Aktualisiert…', 'Version', 'Fehlgeschlagen — bitte erneut', 'Aktualisieren', 'Budgetprüfung', 'Schnellaktionen', 'Buch erstellt'],
 'pt': ["Gerente de carteira IA", 'Livro local · guarda de orçamento · economia', 'Visão geral', 'Adicionar', 'Orçamento', 'Gasto de hoje', 'Gasto do mês', '{n} registros', 'Por ferramenta', 'Por modelo', 'Relatório de economia', 'Contra usar só o modelo mais caro, você economizou', 'Assinaturas sem uso (considere cancelar)', 'Registros recentes', 'Nada este mês — toque em Adicionar', 'Ainda não há livro. Crie um neste computador; os dados ficam aqui.', 'Criar livro em um clique', 'Livro carregado', 'Relatório do mês', 'Verificar orçamentos', 'Dentro do orçamento', 'Sem orçamento — defina em Orçamento', 'Orçamento excedido', 'Perto do limite', 'Orçamento diário (CNY)', 'Orçamento mensal (CNY)', 'Salvar orçamento', 'Orçamento salvo', 'Ferramenta', 'Modelo', 'Tokens de entrada', 'Tokens de saída', 'Valor (CNY, opcional, prevalece)', 'Nota', 'Adicionar em um clique', 'Registrado', 'Modelo fora da tabela: informe um valor ou escolha um conhecido', 'O livro fica neste computador; nada é enviado', 'Verificar atualizações', 'Já está atualizado', 'Nova versão', 'Baixar atualização', 'Atualizando…', 'Versão', 'Algo falhou — tente de novo', 'Atualizar', 'Verificação de orçamento', 'Ações rápidas', 'Livro criado'],
 'ru': ["Менеджер кошелька ИИ", 'Локальная книга · страж бюджета · экономия', 'Обзор', 'Добавить', 'Бюджет', 'Потрачено сегодня', 'Потрачено в этом месяце', 'Записей: {n}', 'По инструментам', 'По моделям', 'Отчёт об экономии', 'По сравнению с самой дорогой моделью вы сэкономили', 'Неиспользуемые подписки (стоит отменить)', 'Последние записи', 'В этом месяце пусто — нажмите Добавить', 'Книги ещё нет. Создайте её на этом компьютере; данные останутся здесь.', 'Создать книгу в один клик', 'Книга загружена', 'Отчёт за месяц', 'Проверить бюджеты', 'В пределах бюджета', 'Бюджет не задан — задайте на странице Бюджет', 'Бюджет превышен', 'Близко к лимиту', 'Дневной бюджет (CNY)', 'Месячный бюджет (CNY)', 'Сохранить бюджет', 'Бюджет сохранён', 'Инструмент', 'Модель', 'Входные токены', 'Выходные токены', 'Сумма (CNY, необязательно, в приоритете)', 'Заметка', 'Добавить в один клик', 'Записано', 'Модели нет в прайсе: введите сумму или выберите известную', 'Книга остаётся на этом компьютере; ничего не загружается', 'Проверить обновления', 'Уже последняя версия', 'Новая версия', 'Скачать обновление', 'Обновление…', 'Версия', 'Ошибка — попробуйте ещё раз', 'Обновить', 'Проверка бюджета', 'Быстрые действия', 'Книга создана'],
 'ar': ["مدير محفظة الذكاء الاصطناعي", 'دفتر محلي · حارس ميزانية · تقرير توفير', 'نظرة عامة', 'إضافة قيد', 'الميزانية', 'إنفاق اليوم', 'إنفاق هذا الشهر', '{n} قيود', 'حسب الأداة', 'حسب النموذج', 'تقرير التوفير', 'مقارنة باستخدام أغلى نموذج، وفّرت', 'اشتراكات غير مستخدمة (فكّر في الإلغاء)', 'أحدث القيود', 'لا شيء هذا الشهر — اضغط إضافة قيد', 'لا دفتر بعد. أنشئ واحدًا على هذا الحاسوب؛ البيانات تبقى هنا.', 'إنشاء الدفتر بنقرة واحدة', 'تم تحميل الدفتر', 'تقرير هذا الشهر', 'فحص الميزانيات', 'ضمن الميزانية', 'لا ميزانية — عيّنها في صفحة الميزانية', 'تجاوز الميزانية', 'قريب من الحد', 'الميزانية اليومية (يوان)', 'الميزانية الشهرية (يوان)', 'حفظ الميزانية', 'تم حفظ الميزانية', 'الأداة', 'النموذج', 'رموز الإدخال', 'رموز الإخراج', 'المبلغ (يوان، اختياري، له الأولوية)', 'ملاحظة', 'إضافة بنقرة واحدة', 'تم التسجيل', 'النموذج غير موجود في الأسعار: أدخل مبلغًا أو اختر نموذجًا معروفًا', 'الدفتر يبقى على هذا الحاسوب؛ لا يُرفع شيء', 'التحقق من تحديثات البرنامج', 'أنت على أحدث إصدار', 'إصدار جديد', 'تنزيل التحديث', 'جارٍ التحديث…', 'الإصدار', 'حدث خطأ — حاول مجددًا', 'تحديث', 'فحص الميزانية', 'إجراءات سريعة', 'تم إنشاء الدفتر'],
}
UI = {lang: dict(zip(_KEYS, row)) for lang, row in _ROWS.items()}
assert all(len(row) == len(_KEYS) for row in _ROWS.values())

HTML = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>AI钱包管家</title>
<link rel="icon" href="data:image/svg+xml,__ICON_URI__">
<style>
:root{--bg:#fff;--side:#f5f5f7;--text:#1d1d1f;--sub:#86868b;--line:#e8e8ed;
--blue:#0071e3;--link:#0066cc;--pill:#f0f0f5;--hover:#ececf1;--sel:#e3e3ea;
--search:#e8e8ed;--card:#fbfbfd;--green:#248a3d;--amber:#b25000;--red:#d70015}
@media (prefers-color-scheme:dark){:root{--bg:#1c1c1e;--side:#242426;--text:#f5f5f7;
--sub:#98989f;--line:#38383a;--link:#2997ff;--pill:#3a3a3c;--hover:#323234;
--sel:#3a3a3c;--search:#3a3a3c;--card:#242426}}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%}
body{font-family:system-ui,"Segoe UI","Microsoft YaHei",sans-serif;background:var(--bg);
color:var(--text);-webkit-font-smoothing:antialiased;font-size:14px}
button{font:inherit;cursor:pointer;background:none;border:0;color:inherit}
button:disabled{cursor:default;opacity:.55}
#app{display:flex;height:100vh;overflow:hidden}
#side{width:248px;flex:0 0 248px;background:var(--side);border-inline-end:1px solid var(--line);
padding:18px 14px;display:flex;flex-direction:column;gap:2px;overflow-y:auto}
.brand{display:flex;gap:11px;align-items:center;padding:2px 8px 16px}
.brand .bicon{width:44px;height:44px;border-radius:10px;overflow:hidden;flex:0 0 44px}
.brand .bicon svg{width:100%;height:100%;display:block}
.brand b{font-size:15px;letter-spacing:-.01em;display:block}
.brand span{font-size:11px;color:var(--sub);line-height:1.4;display:block;margin-top:2px}
.nav{display:flex;align-items:center;gap:9px;width:100%;text-align:start;padding:6px 10px;
border-radius:7px;font-size:14px}
.nav:hover{background:var(--hover)} .nav.on{background:var(--sel);font-weight:600}
.sidehead{font-size:11px;font-weight:600;color:var(--sub);padding:16px 10px 5px}
.sideinfo{padding:4px 10px;font-size:12px;color:var(--sub);line-height:1.7;word-break:break-all}
.sideinfo b{color:var(--text);font-weight:600}
.dot{display:inline-block;width:8px;height:8px;border-radius:50%;background:var(--amber);margin-inline-end:6px}
.dot.ok{background:var(--green)}
#side .spacer{flex:1}
#lang{width:100%;border:1px solid var(--line);background:var(--bg);color:var(--text);
border-radius:8px;padding:6px 8px;font-size:13px;outline:0}
.sidefoot{font-size:11px;color:var(--sub);padding:10px 10px 0;line-height:1.5}
.sidebtn{display:block;width:100%;text-align:start;padding:6px 10px;border-radius:7px;
font-size:13px;color:var(--link)}
.sidebtn:hover{background:var(--hover)} .sidebtn:disabled{color:var(--sub)}
#main{flex:1;overflow-y:auto;display:flex;flex-direction:column}
.page{max-width:980px;width:100%;margin:0 auto;padding:36px 44px 64px;animation:fade .18s ease}
@keyframes fade{from{opacity:0}to{opacity:1}}
h1{font-size:32px;font-weight:700;letter-spacing:-.02em}
.lede{color:var(--sub);font-size:15px;margin-top:6px;line-height:1.55}
section{margin-top:30px}
.sec-head{border-bottom:1px solid var(--line);padding-bottom:10px;margin-bottom:6px;
display:flex;align-items:baseline;gap:12px}
.sec-head h2{font-size:21px;font-weight:700;letter-spacing:-.01em}
.sec-head .hint{color:var(--sub);font-size:12px}
.banner{display:none;background:var(--pill);border-radius:12px;padding:12px 16px;
margin-top:20px;font-size:13px;align-items:center;gap:12px}
.banner.show{display:flex} .banner b{flex:1}
.note{color:var(--sub);font-size:13px;padding:26px 2px;text-align:center;line-height:1.6}
.get{flex:0 0 auto;background:var(--pill);color:var(--link);font-weight:700;font-size:13px;
border-radius:999px;padding:6px 20px;min-width:78px}
.get:hover{background:var(--hover)} .get:disabled{color:var(--sub)}
.get.big{background:var(--blue);color:#fff;padding:9px 32px;font-size:14px}
.get.big:hover{opacity:.88}
.ghost{border:1px solid var(--line);border-radius:999px;padding:7px 18px;font-size:13px;font-weight:500}
.ghost:hover{background:var(--hover)}
.tabs{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px}
.tab{padding:6px 15px;border-radius:999px;background:var(--pill);font-size:13px;font-weight:500}
.tab.on{background:var(--text);color:var(--bg)}
.actions{display:flex;gap:10px;align-items:center;flex-wrap:wrap;margin-top:16px}
textarea{width:100%;border:1px solid var(--line);background:var(--card);color:var(--text);
border-radius:12px;padding:14px;font:inherit;font-size:14px;line-height:1.6;outline:0;resize:vertical}
textarea:focus{border-color:var(--blue)}
input[type=text],input[type=number],select.f{border:1px solid var(--line);background:var(--card);
color:var(--text);border-radius:9px;padding:9px 12px;font:inherit;font-size:14px;outline:0;width:100%}
input:focus,select.f:focus{border-color:var(--blue)}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
.chip{background:var(--pill);border-radius:999px;padding:5px 13px;font-size:12.5px;font-weight:500}
.chip b{font-weight:700}
.chip.high{color:var(--red)} .chip.medium{color:var(--amber)} .chip.low{color:var(--sub)}
.status{margin-top:14px;font-size:13.5px;line-height:1.6}
.status .ok{color:var(--green);font-weight:600}
.status .warn{color:var(--amber);font-weight:600}
.status .bad{color:var(--red);font-weight:600}
.cards{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:24px}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:20px 22px}
.card .k{font-size:12px;color:var(--sub);font-weight:600}
.card .v{font-size:30px;font-weight:700;letter-spacing:-.02em;margin-top:4px}
.card .s{font-size:12px;color:var(--sub);margin-top:4px}
.row{display:flex;align-items:center;gap:14px;padding:12px 2px;border-bottom:1px solid var(--line);width:100%}
.row .rmid{flex:1;min-width:0}
.rname{font-size:14.5px;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.rmeta{font-size:12.5px;color:var(--sub);margin-top:2px;line-height:1.5}
.rval{font-weight:700;font-size:14.5px}
.bar{height:6px;background:var(--pill);border-radius:99px;overflow:hidden;margin-top:8px}
.bar i{display:block;height:100%;background:var(--blue);border-radius:99px}
.bar i.warn{background:var(--amber)} .bar i.over{background:var(--red)}
.form{display:grid;grid-template-columns:1fr 1fr;gap:14px 18px;margin-top:20px;max-width:720px}
.form label{font-size:12px;font-weight:600;color:var(--sub);display:block;margin-bottom:6px}
#toast{position:fixed;left:50%;bottom:28px;transform:translate(-50%,16px);
background:rgba(29,29,31,.92);color:#fff;font-size:13px;padding:10px 18px;border-radius:999px;
opacity:0;pointer-events:none;transition:.22s;max-width:82vw;text-align:center;z-index:30}
#toast.show{opacity:1;transform:translate(-50%,0)}
@media(max-width:820px){#side{display:none}.page{padding:24px 20px 48px}
.cards,.form{grid-template-columns:1fr}}
</style>
</head>
<body>
<div id="app">
  <aside id="side">
    <div class="brand"><div class="bicon">__ICON_SVG__</div>
      <div><b id="btitle"></b><span id="bsub"></span></div></div>
    <div id="nav"></div>
    <div class="sideinfo" id="sideinfo"></div>
    <button class="sidebtn" id="updsw"></button>
    <div class="spacer"></div>
    <select id="lang" aria-label="language"></select>
    <div class="sidefoot" id="sidefoot"></div>
  </aside>
  <main id="main"></main>
</div>
<div id="toast"></div>
<script>
const UI = __UI_JSON__;
const LANG_NAMES = {"zh-CN":"简体中文","en":"English","ja":"日本語","ko":"한국어",
"es":"Español","fr":"Français","de":"Deutsch","pt":"Português","ru":"Русский","ar":"العربية"};
let lang = localStorage.getItem("__LS_KEY__") || "__DEFAULT_LANG__";
if (!UI[lang]) lang = "zh-CN";
let state = null, updateInfo = null, autoChecked = false;
const $ = s => document.querySelector(s);
const ui = () => UI[lang];
const esc = s => String(s ?? "").replace(/[&<>\"']/g, c =>
  ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
function toast(msg){ const t=$("#toast"); t.textContent=msg; t.classList.add("show");
  clearTimeout(t._h); t._h=setTimeout(()=>t.classList.remove("show"),3400); }
async function api(path, body){
  const r = await fetch(path, body ? {method:"POST",
    headers:{"Content-Type":"application/json"}, body:JSON.stringify(body)} : {});
  const data = await r.json().catch(()=>({}));
  if (!r.ok) throw new Error(data.error || r.status);
  return data;
}
function bannerHTML(){
  const u = ui();
  return updateInfo && updateInfo.update
    ? `<div class="banner show"><b>${esc(u.new_version)} ${esc(updateInfo.latest)}</b>
       <button class="get" id="dlupd">${esc(u.download_update)}</button></div>` : "";
}
function bindBanner(){
  const dl = $("#dlupd"); if (!dl) return;
  dl.onclick = async ()=>{ dl.disabled = true; dl.textContent = ui().updating;
    try{ const r = await api("/api/download-update", {}); toast(r.path || ui().up_to_date); }
    catch(e){ toast(String(e.message||e)); }
    dl.disabled = false; dl.textContent = ui().download_update; };
}
async function autoUpdate(){
  try{ updateInfo = await api("/api/check-update", {});
    if (updateInfo.update) render();
  }catch(e){ /* offline: stay quiet, app keeps working */ }
}
function renderSideCommon(navHTML, infoHTML){
  const u = ui();
  document.documentElement.lang = lang;
  document.documentElement.dir = lang === "ar" ? "rtl" : "ltr";
  document.title = u.title;
  $("#btitle").textContent = u.title; $("#bsub").textContent = u.sub;
  $("#nav").innerHTML = navHTML;
  $("#sideinfo").innerHTML = infoHTML;
  const us = $("#updsw"); us.textContent = "↓ " + u.check_update;
  us.onclick = async ()=>{ us.disabled = true; us.textContent = u.updating;
    try{ updateInfo = await api("/api/check-update", {});
      if (updateInfo.update){ render(); toast(u.new_version + " " + updateInfo.latest); }
      else toast(updateInfo.error || u.up_to_date);
    }catch(e){ toast(String(e.message||e)); }
    us.disabled = false; renderSide(); };
  const sel = $("#lang");
  sel.innerHTML = Object.keys(UI).map(l =>
    `<option value="${l}" ${l===lang?"selected":""}>${LANG_NAMES[l]}</option>`).join("");
  sel.onchange = ()=>{ lang=sel.value; localStorage.setItem("__LS_KEY__",lang); load(); };
  $("#sidefoot").textContent = u.privacy;
}
setInterval(()=>fetch("/__ping").catch(()=>{}), 5000);


let view = "overview";
const money = v => "¥" + Number(v || 0).toFixed(2);
async function load(){
  state = await api("/api/state?lang=" + encodeURIComponent(lang));
  renderSide(); render();
  if (!autoChecked){ autoChecked = true; autoUpdate(); }
}
function renderSide(){
  const u = ui();
  const nav = [["overview","◎"],["add","＋"],["budget","◐"]].map(([k,ic]) =>
    `<button class="nav ${view===k?"on":""}" data-nav="${k}"><span>${ic}</span>${esc(u["nav_"+k])}</button>`).join("");
  const info = state
    ? `<span class="dot ${state.exists?"ok":""}"></span><b>${esc(state.exists?u.ledger_ready:u.no_ledger)}</b>` +
      `<br>${esc(state.path)}<br>${esc(u.entries_n.replace("{n}", state.entries_total))}` +
      `<br>${esc(u.version_label)} ${esc(state.version)}`
    : "";
  renderSideCommon(nav, info);
  document.querySelectorAll("[data-nav]").forEach(b=>b.onclick=()=>{
    view = b.dataset.nav; renderSide(); render(); });
}
function checksHTML(){
  const u = ui();
  if (!state.checks.length)
    return `<div class="note">${esc(u.no_budget)}</div>`;
  const label = s => s === "daily" ? u.daily : s === "monthly" ? u.monthly : s.replace("tool:","");
  return state.checks.map(c => {
    const cls = c.level === "over" ? "bad" : c.level === "warn" ? "warn" : "ok";
    const word = c.level === "over" ? u.over : c.level === "warn" ? u.warn : u.all_ok;
    return `<div class="row"><div class="rmid">
      <div class="rname">${esc(label(c.scope))}</div>
      <div class="bar"><i class="${c.level==="ok"?"":c.level}" style="width:${Math.min(100,c.pct)}%"></i></div>
      <div class="rmeta">${money(c.spent)} / ${money(c.limit)} · ${c.pct}% · <span class="${cls}">${esc(word)}</span></div>
      </div></div>`;
  }).join("");
}
function rowsHTML(items){
  if (!items.length) return `<div class="note">${esc(ui().no_data)}</div>`;
  return items.map(([name, val]) =>
    `<div class="row"><div class="rmid"><div class="rname">${esc(name)}</div></div>
     <div class="rval">${money(val)}</div></div>`).join("");
}
function render(){
  const u = ui(), main = $("#main");
  if (!state){ main.innerHTML = `<div class="page"><div class="note">…</div></div>`; return; }
  if (view === "add") return renderAdd(main);
  if (view === "budget") return renderBudget(main);
  const s = state.savings;
  main.innerHTML = `<div class="page">
    <h1>${esc(u.title)}</h1>${bannerHTML()}
    <div class="lede">${esc(u.sub)} · ${esc(u.privacy)}</div>
    ${state.error ? `<div class="banner show"><b>${esc(u.failed)}: ${esc(state.error)}</b></div>` : ""}
    ${!state.exists ? `<section><div class="card">
      <div class="rname">${esc(u.no_ledger)}</div>
      <div class="actions"><button class="get big" id="init">${esc(u.create_ledger)}</button></div>
      </div></section>` : ""}
    <div class="cards">
      <div class="card"><div class="k">${esc(u.today)}</div>
        <div class="v">${money(state.today.total)}</div>
        <div class="s">${esc(u.entries_n.replace("{n}", state.today.count))}</div></div>
      <div class="card"><div class="k">${esc(u.this_month)}</div>
        <div class="v">${money(state.month.total)}</div>
        <div class="s">${esc(u.entries_n.replace("{n}", state.month.count))}</div></div>
    </div>
    <div class="actions">
      <button class="get big" id="report">${esc(u.report_btn)}</button>
      <button class="ghost" id="check">${esc(u.check_btn)}</button>
      <button class="ghost" id="refresh">${esc(u.refresh)}</button>
    </div>
    <section id="checks"><div class="sec-head"><h2>${esc(u.checks_head)}</h2></div>${checksHTML()}</section>
    <section><div class="sec-head"><h2>${esc(u.by_tool)}</h2></div>${rowsHTML(state.month.by_tool)}</section>
    <section><div class="sec-head"><h2>${esc(u.by_model)}</h2></div>${rowsHTML(state.month.by_model)}</section>
    <section><div class="sec-head"><h2>${esc(u.savings)}</h2></div>
      <div class="row"><div class="rmid"><div class="rname">${esc(u.saved_vs)} (${esc(s.premium)})</div></div>
      <div class="rval">${money(s.saved)}</div></div>
      ${s.unused_subs.length ? `<div class="row"><div class="rmid">
        <div class="rname">${esc(u.unused_subs)}</div>
        <div class="rmeta">${esc(s.unused_subs.map(x=>x.name).join(", "))}</div></div>
        <div class="rval">${money(s.unused_cost)}</div></div>` : ""}
    </section>
    <section><div class="sec-head"><h2>${esc(u.recent)}</h2></div>
      ${state.recent.length ? state.recent.map(e =>
        `<div class="row"><div class="rmid"><div class="rname">${esc(e.tool)} · ${esc(e.model)}</div>
         <div class="rmeta">${esc(e.date)} · in ${e.in} / out ${e.out}${e.note?" · "+esc(e.note):""}</div></div>
         <div class="rval">${money(e.cost)}</div></div>`).join("")
        : `<div class="note">${esc(u.no_data)}</div>`}
    </section></div>`;
  bindBanner();
  const init = $("#init");
  if (init) init.onclick = async ()=>{
    try{ state = await api("/api/init", {}); renderSide(); render(); toast(u.created); }
    catch(e){ toast(u.failed + ": " + String(e.message||e)); } };
  $("#report").onclick = async ()=>{ await load();
    toast(u.this_month + " " + money(state.month.total)); };
  $("#check").onclick = async ()=>{ await load();
    const worst = state.checks.some(c=>c.level==="over") ? u.over
      : state.checks.some(c=>c.level==="warn") ? u.warn
      : state.checks.length ? u.all_ok : u.no_budget;
    toast(worst);
    const el = $("#checks"); if (el) el.scrollIntoView({behavior:"smooth"}); };
  $("#refresh").onclick = ()=>load().catch(e=>toast(String(e.message||e)));
}
function renderAdd(main){
  const u = ui();
  main.innerHTML = `<div class="page">
    <h1>${esc(u.nav_add)}</h1>${bannerHTML()}
    <div class="form">
      <div><label>${esc(u.tool)}</label><input type="text" id="f-tool" placeholder="cursor"></div>
      <div><label>${esc(u.model)}</label>
        <input type="text" id="f-model" list="models" placeholder="claude-sonnet">
        <datalist id="models">${state.models.map(m=>`<option value="${esc(m)}">`).join("")}</datalist></div>
      <div><label>${esc(u.in_tokens)}</label><input type="number" id="f-in" min="0" value="0"></div>
      <div><label>${esc(u.out_tokens)}</label><input type="number" id="f-out" min="0" value="0"></div>
      <div><label>${esc(u.cost_opt)}</label><input type="number" id="f-cost" min="0" step="0.01" placeholder=""></div>
      <div><label>${esc(u.note)}</label><input type="text" id="f-note"></div>
    </div>
    <div class="actions"><button class="get big" id="add">${esc(u.add_btn)}</button></div>
    <div class="status" id="addstatus"></div></div>`;
  bindBanner();
  $("#add").onclick = async ()=>{
    const costRaw = $("#f-cost").value;
    const body = {tool: $("#f-tool").value.trim(), model: $("#f-model").value.trim(),
      in_tokens: Number($("#f-in").value || 0), out_tokens: Number($("#f-out").value || 0),
      cost: costRaw === "" ? null : Number(costRaw), note: $("#f-note").value.trim()};
    try{
      const r = await api("/api/add", body);
      state = r.state; renderSide();
      $("#addstatus").innerHTML = `<span class="ok">${esc(u.added)}: ${esc(r.entry.tool)} · ${money(r.entry.cost)}</span>`;
      toast(u.added);
    }catch(e){
      const msg = String(e.message||e);
      $("#addstatus").innerHTML = `<span class="bad">${esc(msg==="unknown_model" ? u.unknown_model : u.failed + ": " + msg)}</span>`;
    } };
}
function renderBudget(main){
  const u = ui(), b = state.budgets || {};
  main.innerHTML = `<div class="page">
    <h1>${esc(u.nav_budget)}</h1>${bannerHTML()}
    <div class="form">
      <div><label>${esc(u.daily)}</label>
        <input type="number" id="b-daily" min="0" step="0.01" value="${b.daily ?? ""}"></div>
      <div><label>${esc(u.monthly)}</label>
        <input type="number" id="b-monthly" min="0" step="0.01" value="${b.monthly ?? ""}"></div>
    </div>
    <div class="actions"><button class="get big" id="save">${esc(u.save_budget)}</button></div>
    <section><div class="sec-head"><h2>${esc(u.checks_head)}</h2></div>${checksHTML()}</section>
    </div>`;
  bindBanner();
  $("#save").onclick = async ()=>{
    const num = id => { const v = $(id).value; return v === "" ? null : Number(v); };
    try{
      state = await api("/api/budget", {daily: num("#b-daily"), monthly: num("#b-monthly")});
      renderSide(); render(); toast(u.budget_saved);
    }catch(e){ toast(u.failed + ": " + String(e.message||e)); } };
}
load().catch(e=>{ $("#main").innerHTML =
  `<div class="page"><div class="note">${esc(String(e))}</div></div>`; });

</script>
</body>
</html>
"""
