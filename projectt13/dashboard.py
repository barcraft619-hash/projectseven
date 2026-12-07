
import streamlit as st
import json
from pathlib import Path

report_path = Path('data/clean/report.json')

if report_path.exists():
    with open(report_path, encoding='utf-8') as f:
        report = json.load(f)

    total = report['input']
    rejected = report['quarantine'] + report['duplicates']

    st.subheader('Отчёт об очистке данных')

    st.metric('Всего строк', total)
    st.metric('Чистые строки', report['clean'])
    st.metric('Дубли', report['duplicates'])
    st.metric('Карантин', report['quarantine'])

    share = rejected / total * 100 if total else 0

    st.metric('Доля отклонённых строк', f'{share:.2f}%')

    st.download_button(
        'Скачать JSON-отчёт',
        data=json.dumps(report, ensure_ascii=False, indent=4),
        file_name='report.json',
        mime='application/json'
    )
else:
    st.warning('Сначала выполните очистку данных.')
