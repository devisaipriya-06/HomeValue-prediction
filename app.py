from flask import Flask, render_template, request, redirect, url_for, flash, session, abort
from werkzeug.security import generate_password_hash, check_password_hash
from authlib.integrations.flask_client import OAuth
from functools import wraps
from pathlib import Path
import sqlite3, os, json, math

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'homevalue-ai-change-this-secret-before-deployment')
oauth = OAuth(app)
if os.environ.get('GOOGLE_CLIENT_ID') and os.environ.get('GOOGLE_CLIENT_SECRET'):
    oauth.register(name='google', client_id=os.environ.get('GOOGLE_CLIENT_ID'), client_secret=os.environ.get('GOOGLE_CLIENT_SECRET'), server_metadata_url='https://accounts.google.com/.well-known/openid-configuration', client_kwargs={'scope': 'openid email profile'})
ROOT = Path(__file__).resolve().parent
DB_PATH = ROOT / 'homevalue.db'
CONTACT = {
    'phone': os.environ.get('BUSINESS_PHONE', '9632587410'),
    'email': os.environ.get('BUSINESS_EMAIL', 'Priya5182@gmail.com'),
    'address': os.environ.get('BUSINESS_ADDRESS', 'vjd'),
    'hours': 'Monday – Saturday, 9 AM – 6 PM'
}
ADMIN_USER = os.environ.get('ADMIN_USERNAME', 'admin')
ADMIN_PASS = os.environ.get('ADMIN_PASSWORD', 'HomeValue@2026')

ROOMS = ['Living room', 'Bedroom', 'Kitchen', 'Bathroom', 'Exterior', 'Full home', 'Others']
STYLES = ['Modern', 'Minimalist', 'Traditional', 'Luxury']
# Multiple visual references for every room/style. These are inspiration images, not supplier/contractor guarantees.
GALLERY = {
'Modern': {
'Living room':['photo-1600210492486-724fe5c67fb0','photo-1600607687939-ce8a6c25118c','photo-1600607687920-4e2a09cf159d'],
'Bedroom':['photo-1611892440504-42a792e24d32','photo-1616594039964-ae9021a400a0','photo-1617104678098-de229db51175'],
'Kitchen':['photo-1600585154340-be6161a56a0c','photo-1600607687920-4e2a09cf159d','photo-1600566753086-00f18fb6b3ea'],
'Bathroom':['photo-1620626011761-996317b8d101','photo-1600566753190-17f0baa2a6c3','photo-1600607687939-ce8a6c25118c'],
'Exterior':['photo-1600585154340-be6161a56a0c','photo-1600607687920-4e2a09cf159d','photo-1600566753086-00f18fb6b3ea'],
'Full home':['photo-1600607687939-ce8a6c25118c','photo-1600210492486-724fe5c67fb0','photo-1600607687920-4e2a09cf159d']},
'Minimalist': {
'Living room':['photo-1616486338812-3dadae4b4ace','photo-1600210492486-724fe5c67fb0','photo-1618221195710-dd6b41faaea6'],
'Bedroom':['photo-1617104678098-de229db51175','photo-1616594039964-ae9021a400a0','photo-1611892440504-42a792e24d32'],
'Kitchen':['photo-1600566753086-00f18fb6b3ea','photo-1600607687939-ce8a6c25118c','photo-1600585154340-be6161a56a0c'],
'Bathroom':['photo-1600566753190-17f0baa2a6c3','photo-1620626011761-996317b8d101','photo-1600607687920-4e2a09cf159d'],
'Exterior':['photo-1600585154340-be6161a56a0c','photo-1600607687920-4e2a09cf159d','photo-1600566753086-00f18fb6b3ea'],
'Full home':['photo-1616486338812-3dadae4b4ace','photo-1600607687939-ce8a6c25118c','photo-1618221195710-dd6b41faaea6']},
'Traditional': {
'Living room':['photo-1600210492486-724fe5c67fb0','photo-1616486338812-3dadae4b4ace','photo-1600607687920-4e2a09cf159d'],
'Bedroom':['photo-1616594039964-ae9021a400a0','photo-1611892440504-42a792e24d32','photo-1617104678098-de229db51175'],
'Kitchen':['photo-1600566753086-00f18fb6b3ea','photo-1600607687939-ce8a6c25118c','photo-1600585154340-be6161a56a0c'],
'Bathroom':['photo-1620626011761-996317b8d101','photo-1600566753190-17f0baa2a6c3','photo-1600607687920-4e2a09cf159d'],
'Exterior':['photo-1600585154340-be6161a56a0c','photo-1600607687920-4e2a09cf159d','photo-1600566753086-00f18fb6b3ea'],
'Full home':['photo-1600210492486-724fe5c67fb0','photo-1616486338812-3dadae4b4ace','photo-1600607687920-4e2a09cf159d']},
'Luxury': {
'Living room':['photo-1600607687939-ce8a6c25118c','photo-1600210492486-724fe5c67fb0','photo-1600607687920-4e2a09cf159d'],
'Bedroom':['photo-1611892440504-42a792e24d32','photo-1616594039964-ae9021a400a0','photo-1617104678098-de229db51175'],
'Kitchen':['photo-1600585154340-be6161a56a0c','photo-1600607687939-ce8a6c25118c','photo-1600566753086-00f18fb6b3ea'],
'Bathroom':['photo-1620626011761-996317b8d101','photo-1600566753190-17f0baa2a6c3','photo-1600607687939-ce8a6c25118c'],
'Exterior':['photo-1600585154340-be6161a56a0c','photo-1600607687920-4e2a09cf159d','photo-1600566753086-00f18fb6b3ea'],
'Full home':['photo-1600607687939-ce8a6c25118c','photo-1600210492486-724fe5c67fb0','photo-1600607687920-4e2a09cf159d']}}

MATERIALS = [
 ('Cement, sand & aggregates', .16, 'Cement, M-sand and graded aggregates'),
 ('Steel & structural work', .18, 'Reinforcement steel and structural components'),
 ('Bricks / blocks', .09, 'Clay bricks or AAC blocks'),
 ('Electrical & plumbing', .10, 'Wires, switches, pipes and fittings'),
 ('Flooring & wall finishes', .12, 'Tiles / stone, adhesives and wall putty'),
 ('Doors, windows & hardware', .09, 'Frames, shutters, glass and hardware'),
 ('Paint & waterproofing', .06, 'Primer, paint and waterproofing products'),
 ('Labour & installation', .14, 'Masonry, carpentry, electrical and plumbing labour'),
 ('Design, transport & contingency', .06, 'Design coordination, transport and contingency')]


def connect():
    con = sqlite3.connect(DB_PATH); con.row_factory = sqlite3.Row; return con

def init_db():
    with connect() as con:
        con.execute('''CREATE TABLE IF NOT EXISTS customers(id INTEGER PRIMARY KEY AUTOINCREMENT,name TEXT NOT NULL,email TEXT UNIQUE NOT NULL,phone TEXT,password_hash TEXT NOT NULL,created_at TEXT DEFAULT CURRENT_TIMESTAMP)''')
        con.execute('''CREATE TABLE IF NOT EXISTS enquiries(
            id INTEGER PRIMARY KEY AUTOINCREMENT, customer_id INTEGER, journey TEXT NOT NULL, property_type TEXT, location TEXT,
            area REAL, bhk TEXT, budget REAL, purpose TEXT, condition_status TEXT, property_age TEXT, design_style TEXT,
            selected_designs TEXT, other_request TEXT, name TEXT NOT NULL, phone TEXT NOT NULL, email TEXT, address TEXT,
            estimate_low REAL, estimate_high REAL, cost_breakdown TEXT, estimate_note TEXT,
            status TEXT DEFAULT 'New', created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(customer_id) REFERENCES customers(id))''')

def money(n): return '₹{:,.0f}'.format(n)
app.jinja_env.filters['inr'] = money

def login_required(fn):
    @wraps(fn)
    def wrapped(*a, **kw):
        if not session.get('customer_id'): flash('Please log in or register to view your enquiries.'); return redirect(url_for('login'))
        return fn(*a, **kw)
    return wrapped

def admin_required(fn):
    @wraps(fn)
    def wrapped(*a, **kw):
        if not session.get('is_admin'): return redirect(url_for('admin_login'))
        return fn(*a, **kw)
    return wrapped

def make_cost_plan(budget, area, kind='new', style='Modern'):
    # Budget-led planning: category allocations are transparent planning assumptions, not supplier quotations.
    if budget <= 0: return None, None, 'Enter your budget to see an indicative budget allocation.'
    if kind == 'new':
        breakdown = [{'name': n, 'amount': round(budget*p), 'share': round(p*100), 'materials': m} for n,p,m in MATERIALS]
        note = 'Budget allocation for an early-stage construction plan. It is not a final construction quote. Land cost, approvals, architect fees, taxes, site conditions and local rates may change the total.'
    else:
        selected = []
        # Renovation mix is tailored to the selected spaces and style.
        factors = [('Civil changes & preparation',.12,'Demolition, masonry repair and surface preparation'),('Flooring / wall finishes',.18,'Tiles, stone, adhesives, putty and wall finishes'),('Carpentry & storage',.20,'Plywood / board, laminate or veneer, fittings'),('Electrical & lighting',.10,'Wiring, switches, fixtures and lights'),('Painting & waterproofing',.10,'Primer, paint and waterproofing where required'),('Furniture / fixtures',.16,'Furniture, sanitaryware or kitchen fittings as applicable'),('Labour & installation',.09,'Skilled labour, fitting and installation'),('Transport & contingency',.05,'Transport, site handling and contingency')]
        for n,p,m in factors: selected.append({'name':n,'amount':round(budget*p),'share':round(p*100),'materials':m})
        breakdown=selected
        note='Budget-based renovation split for discussion. The exact material brands, quantities and labour rates must be confirmed after measurements and a site inspection.'
    # Fix rounding difference in final line so total matches entered budget.
    diff = round(budget) - sum(x['amount'] for x in breakdown)
    breakdown[-1]['amount'] += diff
    return round(budget), breakdown, note

@app.context_processor
def inject_globals(): return {'contact': CONTACT, 'current_customer': session.get('customer_name'), 'is_admin': session.get('is_admin',False)}

@app.route('/')
def home(): return render_template('index.html', styles=STYLES, rooms=ROOMS)

@app.route('/design-gallery')
def design_gallery():
    style=request.args.get('style','Traditional'); room=request.args.get('room','Living room')
    if style not in STYLES: style='Traditional'
    if room not in ROOMS[:-1]: room='Living room'
    photos=GALLERY.get(style,{}).get(room, GALLERY['Traditional']['Living room'])
    return render_template('gallery.html', style=style, room=room, photos=photos, styles=STYLES, rooms=ROOMS[:-1])

@app.route('/submit', methods=['POST'])
def submit():
    f=request.form
    journey=f.get('journey','existing'); purpose=f.get('purpose','renovation')
    name=f.get('name','').strip(); phone=f.get('phone','').strip(); prop=f.get('property_type','').strip(); location=f.get('location','').strip()
    if journey not in ('new','existing') or not all([name,phone,prop,location]): flash('Please complete the required fields.'); return redirect(url_for('home')+'#start')
    try: budget=float(f.get('budget_amount') or 0)
    except ValueError: budget=0
    try: area=float(f.get('area') or 0)
    except ValueError: area=0
    selected=f.getlist('designs'); style=f.get('design_style','Modern')
    estimate, breakdown, note = make_cost_plan(budget,area,'new' if journey=='new' else 'renovation',style) if (journey=='new' or purpose=='renovation') else (None,None,'A reliable current market value needs verified comparable sales for the exact locality and property details. No unsupported valuation has been generated.')
    if journey=='existing' and purpose=='value': estimate=None; breakdown=None; note='We have recorded your property details. A reliable market valuation requires verified comparable local sales/listings and property inspection; this page does not invent a value.'
    with connect() as con:
        cur=con.execute('''INSERT INTO enquiries(customer_id,journey,property_type,location,area,bhk,budget,purpose,condition_status,property_age,design_style,selected_designs,other_request,name,phone,email,address,estimate_low,estimate_high,cost_breakdown,estimate_note)
        VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)''', (session.get('customer_id'),journey,prop,location,area or None,f.get('bhk',''),budget or None,purpose,f.get('condition_status',''),f.get('property_age',''),style,json.dumps(selected),f.get('other_request','').strip(),name,phone,f.get('email','').strip(),f.get('address','').strip(),estimate,estimate,json.dumps(breakdown) if breakdown else None,note))
        enquiry_id=cur.lastrowid
    if not session.get('customer_id'):
        session['last_guest_enquiry'] = enquiry_id
    return redirect(url_for('result', enquiry_id=enquiry_id))

@app.route('/result/<int:enquiry_id>')
def result(enquiry_id):
    with connect() as con: row=con.execute('SELECT * FROM enquiries WHERE id=?',(enquiry_id,)).fetchone()
    if not row: abort(404)
    lead=dict(row); lead['designs']=json.loads(lead.get('selected_designs') or '[]'); lead['breakdown']=json.loads(lead.get('cost_breakdown') or 'null') or []
    # Only the submitting customer or an admin may see the private result.
    if lead.get('customer_id') and lead['customer_id'] != session.get('customer_id') and not session.get('is_admin'): abort(403)
    if not lead.get('customer_id') and not session.get('is_admin') and session.get('last_guest_enquiry') != enquiry_id: abort(403)
    return render_template('result.html', lead=lead)

@app.route('/register',methods=['GET','POST'])
def register():
    if request.method=='POST':
        name=request.form.get('name','').strip(); email=request.form.get('email','').strip().lower(); phone=request.form.get('phone','').strip(); password=request.form.get('password','')
        if not name or not email or len(password)<8: flash('Enter your name, valid email and password with at least 8 characters.'); return render_template('auth.html',mode='register')
        try:
            with connect() as con: cur=con.execute('INSERT INTO customers(name,email,phone,password_hash) VALUES(?,?,?,?)',(name,email,phone,generate_password_hash(password))); cid=cur.lastrowid
        except sqlite3.IntegrityError: flash('This email is already registered. Please log in.'); return render_template('auth.html',mode='register')
        session['customer_id']=cid; session['customer_name']=name; flash('Account created. You are logged in.'); return redirect(url_for('my_enquiries'))
    return render_template('auth.html',mode='register')

@app.route('/login',methods=['GET','POST'])
def login():
    if request.method=='POST':
        email=request.form.get('email','').strip().lower(); password=request.form.get('password','')
        with connect() as con: user=con.execute('SELECT * FROM customers WHERE email=?',(email,)).fetchone()
        if user and check_password_hash(user['password_hash'],password): session['customer_id']=user['id']; session['customer_name']=user['name']; return redirect(url_for('my_enquiries'))
        flash('Email or password is incorrect.')
    return render_template('auth.html',mode='login')

@app.route('/login/google')
def google_login():
    if not os.environ.get('GOOGLE_CLIENT_ID') or not os.environ.get('GOOGLE_CLIENT_SECRET'):
        flash('Google sign-in needs Google OAuth Client ID and Client Secret setup first. Use email/password for now.')
        return redirect(url_for('login'))
    return oauth.google.authorize_redirect(url_for('google_callback', _external=True))

@app.route('/login/google/callback')
def google_callback():
    token = oauth.google.authorize_access_token()
    info = token.get('userinfo') or oauth.google.userinfo()
    email = (info.get('email') or '').lower()
    name = info.get('name') or email.split('@')[0]
    if not email:
        flash('Google did not return an email address. Please use email/password login.')
        return redirect(url_for('login'))
    with connect() as con:
        user = con.execute('SELECT * FROM customers WHERE email=?', (email,)).fetchone()
        if user:
            cid = user['id']
        else:
            cur = con.execute('INSERT INTO customers(name,email,phone,password_hash) VALUES(?,?,?,?)', (name,email,'',generate_password_hash(os.urandom(24).hex())))
            cid = cur.lastrowid
    session['customer_id'] = cid
    session['customer_name'] = name
    return redirect(url_for('my_enquiries'))

@app.route('/logout')
def logout(): session.pop('customer_id',None); session.pop('customer_name',None); return redirect(url_for('home'))

@app.route('/my-enquiries')
@login_required
def my_enquiries():
    with connect() as con: leads=con.execute('SELECT * FROM enquiries WHERE customer_id=? ORDER BY created_at DESC',(session['customer_id'],)).fetchall()
    return render_template('my_enquiries.html',leads=leads)

@app.route('/admin/login',methods=['GET','POST'])
def admin_login():
    if request.method=='POST':
        if request.form.get('username')==ADMIN_USER and request.form.get('password')==ADMIN_PASS: session['is_admin']=True; return redirect(url_for('admin_dashboard'))
        flash('Admin username or password is incorrect.')
    return render_template('admin_login.html')

@app.route('/admin/logout')
def admin_logout(): session.pop('is_admin',None); return redirect(url_for('home'))

@app.route('/admin')
@app.route('/admin/dashboard')
@admin_required
def admin_dashboard():
    with connect() as con:
        leads=con.execute('SELECT * FROM enquiries ORDER BY created_at DESC').fetchall()
        total=con.execute('SELECT COUNT(*) FROM enquiries').fetchone()[0]
        new_count=con.execute("SELECT COUNT(*) FROM enquiries WHERE status='New'").fetchone()[0]
        customers=con.execute('SELECT COUNT(*) FROM customers').fetchone()[0]
    return render_template('admin.html',leads=leads,total=total,new_count=new_count,customers=customers)

@app.route('/admin/enquiry/<int:eid>/status',methods=['POST'])
@admin_required
def update_status(eid):
    status=request.form.get('status','New')
    if status not in ('New','Contacted','In Progress','Completed','Closed'): abort(400)
    with connect() as con: con.execute('UPDATE enquiries SET status=? WHERE id=?',(status,eid))
    flash('Enquiry status updated.'); return redirect(url_for('admin_dashboard'))

@app.route('/about')
def about(): return render_template('about.html')

@app.route('/contact')
def contact_page(): return render_template('contact.html')

if __name__=='__main__':
    init_db()
    app.run(host='127.0.0.1',port=5000,debug=True)
