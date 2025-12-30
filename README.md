## Silent Revenue Leak Detector

Silent Revenue Leak Detector is a Python-based dashboard that helps find
hidden revenue loss in an application.

Usually, companies only see total revenue numbers.
This project goes one step deeper and shows **where revenue is getting lost**
because of payment failures, cart abandonment, and user behavior issues.

I built this project to understand how data analytics is used in real
business scenarios, not just for reports but for decision-making.

---

## Why I built this project

Most dashboards answer only one question:

> “How much revenue did we make today?”

But they don’t clearly answer:
- Why did revenue drop?
- Where are users leaving the checkout?
- Which users or devices are causing more failures?
- How much money is being lost silently?

This project helps answer those questions.

---

## What this project shows

- Payment failure rate and revenue lost
- Cart abandonment rate
- Analysis by user type (new / returning)
- Device-wise and city-wise impact
- Date range filtering
- Simple business insights and suggestions
- Option to download filtered data

---

## Tech stack used

- Python
- Pandas
- Streamlit

---

## How it works (simple flow)

1. Transaction and user behavior data is loaded
2. Key metrics like failure rate and revenue loss are calculated
3. Filters are applied (user type, device, city, date)
4. The dashboard highlights problem areas
5. Insights help understand where action is needed

---

## How to run the project

```bash
pip install -r requirements.txt
streamlit run src/app.py
