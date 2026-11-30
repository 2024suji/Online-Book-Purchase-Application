from django import forms
from django.contrib.auth.models import User
from bookapp.models import Carts,Orders



class UserRegister(forms.ModelForm):
    class Meta:
        model=User
        fields=['first_name','last_name','username','password','email']
        widgets={
            'first_name':forms.TextInput(attrs={'class':'form-control','placeholder':'FirstName', 'style':'color: black;'}),
            'last_name':forms.TextInput(attrs={'class':'form-control','placeholder':'LastName', 'style':'color: black;'}),
            'username':forms.TextInput(attrs={'class':'form-control','placeholder':'UserName', 'style':'color: black;'}),
            'password':forms.PasswordInput(attrs={'class':'form-control','placeholder':'Password', 'style':'color: black;'}),
            'email':forms.EmailInput(attrs={'class':'form-control','placeholder':'Email', 'style':'color: black;'})
        }

class UserLogin(forms.ModelForm):
    class Meta:
        model=User
        fields=['username','password']
        widgets={
            'username':forms.TextInput(attrs={'class':'form-control','placeholder':'UserName','style':'color: black;'}),
            'password':forms.PasswordInput(attrs={'class':'form-control','placeholder':'Password','style':'color: black;'}),

            

        }

class CartForm(forms.ModelForm):
    class Meta:
        model=Carts
        fields=['quantity']
        widgets={
            'quantity':forms.NumberInput(attrs={'class':'form-control'})
        }

class OrderForm(forms.ModelForm):
    class Meta:
        model=Orders
        fields=['address','email']
        widgets={
            'address':forms.TextInput(attrs={'class':'form-control'}),
            'email':forms.EmailInput(attrs={'class':'form-control'})

        }
          
            
            