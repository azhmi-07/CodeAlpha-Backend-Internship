from flask import Flask, request, redirect, render_template
app = Flask(__name__)
events = []
registrations = []

@app.route('/')
def home():
    for e in events:
        e['count'] = len([r for r in registrations if r['event_id'] == e['id']])
    return render_template('index.html', events=events)

@app.route('/create', methods=['POST'])
def create():
    events.append({'id': len(events)+1, 'title': request.form.get('title'), 'date': request.form.get('date'), 'location': request.form.get('location')})
    return redirect('/')

@app.route('/register', methods=['POST'])
def register():
    eid = int(request.form.get('event_id'))
    ev = next((x for x in events if x['id'] == eid), None)
    registrations.append({'event_id': eid, 'event_title': ev['title'] if ev else 'Unknown', 'name': request.form.get('name'), 'email': request.form.get('email')})
    return redirect('/')

@app.route('/registrations')
def view_regs():
    return render_template('regs.html', registrations=registrations)

if __name__ == '__main__':
    app.run(debug=True, port=5001)
