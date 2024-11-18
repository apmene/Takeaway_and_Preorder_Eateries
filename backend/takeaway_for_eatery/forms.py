from flask_wtf import FlaskForm
from wtforms import StringField,PasswordField,SubmitField,IntegerField, RadioField, HiddenField, FieldList, FormField,FloatField
from wtforms.validators import Length, EqualTo, DataRequired, ValidationError,NumberRange,Email
from takeaway_for_eatery.models import Eatery

class RegisterForm(FlaskForm):

    name = StringField(label="Eatery Name : ", validators=[Length(min=2, max=50), DataRequired()])
    manager_name = StringField(label="Eatery Manager Name : ", validators=[Length(min=2, max=50), DataRequired()])
    phone_number = StringField(label="Phone Number : ", validators=[Length(min = 10, max = 10), DataRequired()])
    email_id = StringField(label="Email ID : ", validators=[DataRequired(),Email()])
    working_hours = StringField(label="Working Hours : ", validators=[DataRequired()])
    description = StringField(label="Description to be displayed : ", validators=[DataRequired()])
    username = StringField(label="Username : ", validators=[Length(min=2, max=20), DataRequired()])
    password1 = PasswordField(label="Password : ", validators=[Length(min = 2),DataRequired()])
    password2 = PasswordField(label="Confirm Password : ", validators=[EqualTo('password1'), DataRequired()])
    submit = SubmitField(label="Create Account")

    def validate_username(self,username_to_check):
        eatery = Eatery.find_by_username(username = username_to_check.data)
        if eatery:
            raise ValidationError('Username already exists! Please try a different username.')
    
    def validate_name(self,name_to_check):
        eatery = Eatery.find_by_name(name = name_to_check.data)
        if eatery:
            raise ValidationError('Eatery already exists!')
        
    def validate_email_id(self,email_id_to_check):
        eatery = Eatery.find_by_email_id(email_id=email_id_to_check.data)
        if eatery:
            raise ValidationError('Account associated with this Email ID already exists! Only one account per Email ID is allowed.')
        
    def validate_phone_number(self,phone_number_to_check):
        eatery = Eatery.find_by_phone_number(phone_number=phone_number_to_check.data)
        if eatery:
            raise ValidationError('Account associated with this phone number already exists! Only one account per phone number is allowed.')
        


class LoginForm(FlaskForm):
    username = StringField(label="Username : ", validators=[Length(min=2, max=20), DataRequired()])
    password = PasswordField(label="Password : ", validators=[Length(min = 2),DataRequired()])
    submit = SubmitField(label="Sign In")

class PasswordResetForm(FlaskForm):
    username = StringField(label="Username : ", validators=[Length(min=2, max=20), DataRequired()])
    password1 = PasswordField(label="New Password : ", validators=[Length(min = 2),DataRequired()])
    password2 = PasswordField(label="Confirm New Password : ", validators=[EqualTo('password1'), DataRequired()])
    submit = SubmitField(label="Save Changes")

class ItemForm(FlaskForm):
    item_name = StringField(label='Item Name', validators=[DataRequired()], render_kw={'readonly': True})
    item_price = FloatField(label='item price', validators=[DataRequired()], render_kw={'readonly': True})
    item_id = HiddenField(label='item id',validators=[DataRequired()])
    item_description = StringField(label='item description', validators=[DataRequired()], render_kw={'readonly':True})
    item_eatery = HiddenField(label="item eatery", validators=[DataRequired()])

class MenuForm(FlaskForm):
    items = FieldList(FormField(ItemForm), min_entries=0)

    def clear_items(self):
        while len(self.items) > 0:
            self.items.pop_entry()
            


    
