import os
from flask import Flask, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Don Bosco Youth Technical Institute | Lilongwe</title>
    <style>
        :root {
            --primary: #146b2c;
            --primary-dark: #0d4d1f;
            --accent: #eab308;
            --accent-hover: #ca8a04;
            --bg: #f8faf9;
            --surface: #ffffff;
            --text: #111827;
            --muted: #52606d;
            --border: #e2e8e5;
        }
        * { box-sizing: border-box; margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }
        body { background: var(--bg); color: var(--text); line-height: 1.5; padding-bottom: 80px; }

        header {
            background: var(--primary-dark);
            color: #fff;
            padding: 16px 20px;
            position: sticky;
            top: 0;
            z-index: 100;
            border-bottom: 3px solid var(--accent);
        }
        .brand { font-weight: 700; font-size: 1.02rem; letter-spacing: 0.3px; }
        .sub-brand { font-size: 0.78rem; color: #fde047; margin-top: 2px; }

        .hero {
            background: linear-gradient(150deg, var(--primary-dark) 0%, var(--primary) 100%);
            color: #fff;
            padding: 32px 20px;
        }
        .badge {
            display: inline-block;
            background: var(--accent);
            color: #111827;
            padding: 4px 10px;
            border-radius: 20px;
            font-size: 0.74rem;
            font-weight: 700;
            margin-bottom: 12px;
        }
        .hero h1 { font-size: 1.55rem; line-height: 1.25; margin-bottom: 10px; }
        .hero p { font-size: 0.92rem; color: #f1f5f9; margin-bottom: 20px; }
        .btn-group { display: flex; gap: 10px; flex-wrap: wrap; }
        .btn {
            padding: 11px 16px;
            border-radius: 8px;
            font-weight: 700;
            font-size: 0.88rem;
            border: none;
            cursor: pointer;
            text-decoration: none;
            display: inline-flex;
            align-items: center;
            justify-content: center;
        }
        .btn-accent { background: var(--accent); color: #111827; }
        .btn-accent:hover { background: var(--accent-hover); }
        .btn-outline { background: rgba(255,255,255,0.12); color: #fff; border: 1px solid rgba(255,255,255,0.35); }

        .container { padding: 20px; max-width: 600px; margin: 0 auto; }
        .section-title { font-size: 1.15rem; font-weight: 700; margin-bottom: 4px; color: var(--primary-dark); }
        .section-sub { font-size: 0.84rem; color: var(--muted); margin-bottom: 16px; }

        .tabs { display: flex; gap: 8px; overflow-x: auto; padding-bottom: 8px; margin-bottom: 14px; }
        .tab {
            padding: 6px 14px;
            border-radius: 20px;
            background: var(--surface);
            border: 1px solid var(--border);
            font-size: 0.8rem;
            font-weight: 600;
            color: var(--muted);
            white-space: nowrap;
            cursor: pointer;
        }
        .tab.active { background: var(--primary); color: #fff; border-color: var(--primary); }

        .card {
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: 10px;
            padding: 16px;
            margin-bottom: 12px;
            box-shadow: 0 1px 3px rgba(0,0,0,0.04);
        }
        .card-top { display: flex; justify-content: space-between; align-items: flex-start; gap: 10px; }
        .card h3 { font-size: 0.98rem; color: var(--text); }
        .tag {
            font-size: 0.7rem;
            font-weight: 700;
            padding: 3px 8px;
            border-radius: 6px;
            background: #fef9c3;
            color: #854d0e;
            border: 1px solid #fde047;
            white-space: nowrap;
        }
        .card p { font-size: 0.83rem; color: var(--muted); margin: 8px 0 12px; }
        .meta { display: flex; justify-content: space-between; font-size: 0.78rem; color: var(--text); border-top: 1px solid var(--border); padding-top: 10px; }

        .info-box {
            background: var(--surface);
            border-left: 4px solid var(--primary);
            border-radius: 8px;
            padding: 16px;
            margin-top: 20px;
            border-top: 1px solid var(--border);
            border-right: 1px solid var(--border);
            border-bottom: 1px solid var(--border);
        }
        .info-box h4 { font-size: 0.95rem; margin-bottom: 8px; color: var(--primary-dark); }
        .info-box ul { padding-left: 18px; font-size: 0.84rem; color: var(--muted); }
        .info-box li { margin-bottom: 6px; }

        .sticky-bar {
            position: fixed;
            bottom: 0;
            left: 0;
            right: 0;
            background: var(--surface);
            border-top: 1px solid var(--border);
            padding: 10px 16px;
            display: flex;
            gap: 10px;
            z-index: 100;
        }
        .sticky-bar .btn { flex: 1; }

        .modal {
            display: none;
            position: fixed;
            inset: 0;
            background: rgba(17, 24, 39, 0.65);
            z-index: 200;
            align-items: center;
            justify-content: center;
            padding: 16px;
        }
        .modal-content {
            background: var(--surface);
            border-radius: 12px;
            padding: 20px;
            width: 100%;
            max-width: 420px;
            border-top: 4px solid var(--primary);
        }
        .modal-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px; }
        .close-btn { background: none; border: none; font-size: 1.3rem; cursor: pointer; color: var(--muted); }
        input, select, textarea {
            width: 100%;
            padding: 10px;
            margin-bottom: 10px;
            border: 1px solid var(--border);
            border-radius: 6px;
            font-size: 0.88rem;
        }
    </style>
</head>
<body>

<header>
    <div class="brand">DON BOSCO YOUTH TECHNICAL INSTITUTE</div>
    <div class="sub-brand">Area 23, Tsabango, Lilongwe • "Hard Work & Vision"</div>
</header>

<section class="hero">
    <span class="badge">2027 INTAKE APPLICATIONS OPEN</span>
    <h1>Practical Technical & Vocational Training for Self-Reliance</h1>
    <p>TEVET-accredited trade programmes designed to equip Malawian youth with hands-on industry skills.</p>
    <div class="btn-group">
        <button class="btn btn-accent" onclick="openModal('inquiryModal')">Quick Admission Inquiry</button>
        <button class="btn btn-outline" onclick="openModal('feesModal')">Download Fee Structure (PDF)</button>
    </div>
</section>

<div class="container">
    <div class="section-title">Trade & Commercial Programmes</div>
    <div class="section-sub">Filter by department to view entry requirements and duration.</div>

    <div class="tabs">
        <div class="tab active" onclick="filterCourses('all', this)">All Trades</div>
        <div class="tab" onclick="filterCourses('engineering', this)">Engineering & Auto</div>
        <div class="tab" onclick="filterCourses('ict', this)">ICT & Business</div>
        <div class="tab" onclick="filterCourses('hospitality', this)">Fashion & Design</div>
    </div>

    <div id="courseList">
        <div class="card" data-cat="engineering">
            <div class="card-top">
                <h3>Automobile Mechanics</h3>
                <span class="tag">TEVET Level 1–3</span>
            </div>
            <p>Engine diagnostics, vehicle servicing, electrical systems, and workshop safety.</p>
            <div class="meta"><span><strong>Entry:</strong> MSCE / JCE</span><span><strong>Duration:</strong> 1–2 Years</span></div>
        </div>

        <div class="card" data-cat="ict">
            <div class="card-top">
                <h3>Information & Communication Technology</h3>
                <span class="tag">TEVET Level 1–3</span>
            </div>
            <p>Computer maintenance, networking fundamentals, office productivity, and basic web systems.</p>
            <div class="meta"><span><strong>Entry:</strong> MSCE</span><span><strong>Duration:</strong> 1–2 Years</span></div>
        </div>

        <div class="card" data-cat="engineering">
            <div class="card-top">
                <h3>Electrical Installation & Electronics</h3>
                <span class="tag">TEVET Level 1–3</span>
            </div>
            <p>Domestic and industrial wiring, solar PV installation, and fault troubleshooting.</p>
            <div class="meta"><span><strong>Entry:</strong> MSCE / JCE</span><span><strong>Duration:</strong> 1–2 Years</span></div>
        </div>

        <div class="card" data-cat="hospitality">
            <div class="card-top">
                <h3>Tailoring, Fashion & Designing</h3>
                <span class="tag">TEVET Level 1–3</span>
            </div>
            <p>Garment construction, pattern drafting, industrial sewing, and apparel finishing.</p>
            <div class="meta"><span><strong>Entry:</strong> JCE / MSCE</span><span><strong>Duration:</strong> 1–2 Years</span></div>
        </div>

        <div class="card" data-cat="ict">
            <div class="card-top">
                <h3>Accounting & Business Studies</h3>
                <span class="tag">Professional</span>
            </div>
            <p>Bookkeeping, financial accounting, entrepreneurship, and small business management.</p>
            <div class="meta"><span><strong>Entry:</strong> MSCE</span><span><strong>Duration:</strong> 1–2 Years</span></div>
        </div>
    </div>

    <div class="info-box">
        <h4>Admission Checklist & Campus Info</h4>
        <ul>
            <li><strong>Required Documents:</strong> Copy of MSCE/JCE certificate, National ID or birth certificate, and 2 passport photos.</li>
            <li><strong>Campus Location:</strong> Don Bosco Campus, Area 23 (Tsabango), P.O. Box 30254, Lilongwe 3.</li>
            <li><strong>Office Hours:</strong> Monday – Friday, 7:30 AM – 4:30 PM.</li>
        </ul>
    </div>
</div>

<div class="sticky-bar">
    <button class="btn btn-outline" style="color: var(--primary-dark); border-color: var(--primary);" onclick="openModal('feesModal')">Fee PDF</button>
    <button class="btn btn-accent" onclick="openModal('inquiryModal')">Ask Admissions</button>
</div>

<div class="modal" id="inquiryModal">
    <div class="modal-content">
        <div class="modal-header">
            <h3>Send Admission Inquiry</h3>
            <button class="close-btn" onclick="closeModal('inquiryModal')">&times;</button>
        </div>
        <form onsubmit="submitForm(event)">
            <input type="text" placeholder="Full Name (Student or Guardian)" required>
            <input type="tel" placeholder="Phone / WhatsApp Number (e.g. 099...)" required>
            <select required>
                <option value="">Select Trade of Interest...</option>
                <option>Automobile Mechanics</option>
                <option>Information & Communication Technology</option>
                <option>Electrical Installation</option>
                <option>Tailoring & Fashion Design</option>
                <option>Accounting & Business</option>
            </select>
            <textarea rows="3" placeholder="Your question (e.g., intake dates, boarding, fees)..."></textarea>
            <button type="submit" class="btn btn-accent" style="width: 100%;">Submit to Admissions Office</button>
        </form>
        <p id="formMsg" style="display:none; color: #146b2c; font-size: 0.85rem; margin-top: 10px; font-weight: 600;">
            Inquiry received! Our admissions desk will respond via SMS/WhatsApp.
        </p>
    </div>
</div>

<div class="modal" id="feesModal">
    <div class="modal-content">
        <div class="modal-header">
            <h3>2027 Fee Structure & Prospectus</h3>
            <button class="close-btn" onclick="closeModal('feesModal')">&times;</button>
        </div>
        <p style="font-size: 0.85rem; color: var(--muted); margin-bottom: 14px;">
            Download the official PDF breakdown for tuition, workshop consumables, and TEVET exam fees.
        </p>
        <div style="background: #f1f5f9; padding: 12px; border-radius: 8px; font-size: 0.82rem; margin-bottom: 14px;">
            <strong>DBYTI_2027_Fee_Schedule.pdf</strong><br>
            <span style="color: var(--muted);">Updated for January & July Intakes • 240 KB</span>
        </div>
        <button class="btn btn-accent" style="width: 100%;" onclick="alert('Demo Action: Official School Fee PDF will download here once connected.')">
            Download PDF Now
        </button>
    </div>
</div>

<script>
    function filterCourses(category, tabEl) {
        document.querySelectorAll('.tab').forEach(t => t.classList.remove('active'));
        tabEl.classList.add('active');
        document.querySelectorAll('.card').forEach(card => {
            if (category === 'all' || card.dataset.cat === category) {
                card.style.display = 'block';
            } else {
                card.style.display = 'none';
            }
        });
    }

    function openModal(id) {
        document.getElementById(id).style.display = 'flex';
    }

    function closeModal(id) {
        document.getElementById(id).style.display = 'none';
    }

    function submitForm(e) {
        e.preventDefault();
        document.getElementById('formMsg').style.display = 'block';
        setTimeout(() => {
            closeModal('inquiryModal');
            document.getElementById('formMsg').style.display = 'none';
            e.target.reset();
        }, 1800);
    }
</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML_TEMPLATE)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
