from takeaway_for_eatery import app
from flask import render_template,redirect, url_for, request, flash, make_response, session, jsonify
from takeaway_for_eatery.forms import RegisterForm, LoginForm, PasswordResetForm,ItemForm,MenuForm
from takeaway_for_eatery.models import Item,Eatery
from flask_login import login_user, current_user, login_required, logout_user
from wtforms.validators import ValidationError

@app.route('/takeaway/eatery/base')
@login_required
def base_page():
    print("lite")
    pendingorderlist=Eatery.get_pending_orders_by_eatery(current_user.name)
    print (pendingorderlist)
    
    return render_template("base.html", eatery = current_user,orderlist=pendingorderlist)

@app.route('/takeaway/eatery/home')
@login_required
def home_page():
    return render_template("eatery_home_page.html", eatery = current_user)


@app.route('/takeaway/eatery/menu')
@login_required
def menu_page():
    itemsdata=Item.find_by_eatery_name(current_user.name)
    itemobjlist=[]
    for i in range(len(itemsdata)):
        itemobjlist.append(Item.find_by_item_id(itemsdata[i]['item_id']))
    print (itemobjlist)
    return render_template("eatery_menu_page.html", eatery = current_user,item_list=itemsdata)  

@app.route('/takeaway/eatery/myprofile')
@login_required
def profile_page():
    return render_template("eatery_profile.html", eatery = current_user)

@app.route('/takeaway/eatery/logout', methods=['POST'])
@login_required
def logout():
    logout_user()
    return redirect(url_for('login_page'))

@app.after_request
def add_header(response):
    response.headers['Cache-Control'] = 'no-store'
    response.headers['Pragma'] = 'no-cache'
    response.headers['Expires'] = '0'
    return response


@app.route('/')
def first_page():
    return redirect(url_for('login_page'))

@app.route('/register', methods=['GET','POST'])
def register_page():
    form = RegisterForm()
    if form.validate_on_submit():
        eatery = Eatery(name = form.name.data,
                        manager_name=form.manager_name.data,
                        phone_number = form.phone_number.data,
                        email_id= form.email_id.data,
                        working_hours=form.working_hours.data,
                        description=form.description.data, 
                        username = form.username.data,
                        password = form.password1.data)
        eatery.save_to_database()
        login_user(eatery)
        flash(f'You are succesfully logged in as : {eatery.name}', category = 'success')
        return redirect(url_for('base_page'))
    if form.errors !={}:
        for field, errors in form.errors.items():
            for error in errors:
                flash(f"Error in {field}: {error}", category='error')
    return render_template('eatery_sign_up_form.html', form = form)


@app.route('/login', methods=['GET','POST'])
def login_page():
    form = LoginForm()
    if form.validate_on_submit():
        attempted_eatery = Eatery.find_by_username(username = form.username.data)
        if attempted_eatery:
            if attempted_eatery.check_password_correction(attempted_password = form.password.data):
                login_user(attempted_eatery)
                flash(f'You are succesfully logged in as : {attempted_eatery.name}', category = 'success')
                return redirect(url_for('home_page'))
            else:
                flash('Username and password do not match! Please try again.', category = 'error')
        else:
            flash('Eatery not found', category='error')
    return render_template('eatery_login_form.html', form = form)
    

@app.route('/passwordreset', methods = ['GET','POST'])
def password_reset_page():
    form = PasswordResetForm()
    if form.validate_on_submit():
        attempted_eatery = Eatery.find_by_username(username=form.username.data)
        if attempted_eatery:
            attempted_eatery.reset_password(username=attempted_eatery.username, new_plain_text_password=form.password1.data)
            flash('Changes Saved Succesfully!', category='success')
            return redirect(url_for('login_page'))
        else:
            flash('Eatery not found', category='error')
    if form.errors !={}:
        for field, errors in form.errors.items():
            for error in errors:
                flash(f"Error in {field}: {error}", category='error')
    return render_template('eatery_password_reset_form.html', form = form)



@app.route('/takeaway/eatery/addnewitem', methods=['GET','POST'])
@login_required
def new_item_page():
    form=ItemForm()
    if form.validate_on_submit():
        Item.add_new_item(form.item_name.data,current_user.name,form.item_description.data,form.item_price.data)
        flash(f"Item added to menu", category='success')
        return redirect(url_for('menu_page'))
    return render_template("eatery_new_item_page.html", eatery = current_user, form=form)


