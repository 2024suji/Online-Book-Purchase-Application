from django.shortcuts import render,redirect
from django.views import View
from bookapp.forms import UserRegister,UserLogin,CartForm,OrderForm
from django.contrib.auth.models import User
from django.contrib import messages
from django.http import HttpResponse
from django.contrib.auth import authenticate,login,logout
from bookapp.models import Products,Carts,Orders
from django.core.mail import send_mail,settings
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Sum




# Create your views here.

class HomeView(View):
    def get(self,request):
        return render(request,'index.html')


class UserRegisterView(View):
    def get(self, request, *args, **kwargs):
        form = UserRegister()
        return render(request, 'user_register.html', {'form': form})

    def post(self, request, *args, **kwargs):
        form = UserRegister(request.POST)

        if form.is_valid():
            User.objects.create_user(**form.cleaned_data)

            messages.success(request, 'Registration successful! Please login.')

            return redirect('log_view')

        else:
            messages.error(request, 'Registration failed! Please try again.')
            return render(request, 'user_register.html', {'form': form})


# class UserRegisterView(View):
#     def get(self,request,*args,**kwargs):
#         form=UserRegister()
#         return render(request,'user_register.html',{'form':form})

#     def post(self,request,*args,**kwargs):
#         form=UserRegister(request.POST)
#         if form.is_valid():
#             User.objects.create_user(**form.cleaned_data)
#             messages.success(request,'Registeration successful')
#             # return HttpResponse('success')
#             return redirect('log_view')

#         else:
#             messages.error(request,'invalid')
#             return redirect('home')


class UserLoginView(View):
    def get(self, request):
        form = UserLogin()
        return render(request, 'user_login.html', {'form': form})

    def post(self, request):
        uname = request.POST.get('username')
        psw = request.POST.get('password')

        user = authenticate(request, username=uname, password=psw)

        if user is not None:
            login(request, user)
            messages.success(request, 'Login Successful')
            return redirect('product_view')

        else:
            messages.error(request, 'Invalid Credentials')
            return redirect('log_view')

        

# class UserLoginView(View):
#     def get(self,request):
#         form=UserLogin()
#         return render(request,'user_login.html',{'form':form})

#     def post(self,request):
#         uname=request.POST.get('username')
#         psw=request.POST.get('password')
#         user=authenticate(request,username=uname,password=psw)
#         if user:
#             login(request,user)
#             messages.success(request,'Login Successful')
#             return redirect('home')
#         else:
#             messages.error(request,'Invalid Credentials')
#             return redirect('log_view')


class UserLogOutView(View):
    def get(self,request):
        logout(request)
        # messages.success(request,'LogOut Successful')
        return render(request, 'logout.html')


class ProductView(LoginRequiredMixin, View):

    login_url = 'log_view'

    def handle_no_permission(self):
        messages.warning(self.request, 'Please Login First to View Products')
        return redirect(self.login_url)

    def get(self, request):
        data = Products.objects.all()
        return render(request, 'product_view.html', {'products': data})

# class ProductView(View):
#     def get(self,request):
#         data=Products.objects.all()
#         return render(request,'product_view.html',{'products':data})

class ProductDetailView(View):
    def get(self,request,*args,**kwargs):
        id=kwargs.get('id')
        product=Products.objects.get(id=id)
        return render(request,'productdetail_view.html',{'product':product}) 

class AddToCartView(View):
    def get(self, request, *args, **kwargs):
        form = CartForm()
        id = kwargs.get('id')
        product = Products.objects.get(id=id)
        return render(request, 'addtocart.html', {
            'form': form,
            'product': product
        })

    def post(self, request, *args, **kwargs):
        u = request.user
        id = kwargs.get('id')
        p = Products.objects.get(id=id)
        q = int(request.POST.get('quantity', 1))

        cart, created = Carts.objects.get_or_create(
            user=u,
            product=p,
            status='in-cart',
            defaults={'quantity': q}
        )

        if not created:
            cart.quantity += q
            cart.save()

        return redirect('home')

# class AddToCartView(View):
#     def get(self,request,*args,**kwargs):
#         form=CartForm()
#         id=kwargs.get('id')
#         product=Products.objects.get(id=id)
#         return render(request,'addtocart.html',{'form':form,'product':product})

#     def post(self,request,*args,**kwargs):
#         u=request.user
#         id=kwargs.get('id')
#         p=Products.objects.get(id=id)
#         q=request.POST.get('quantity')
#         Carts.objects.create(user=u,quantity=q,product=p)
#         return redirect('home')

class CartListView(View):
    def get(self,request,*args,**kwargs):
        cart=Carts.objects.filter(user=request.user).exclude(status='order-placed')
        print(cart)
        return render(request,'cartlist.html',{'cart':cart})

class PlaceOrderView(View):
    def get(self,request,*args,**kwargs):
        form=OrderForm()
        return render(request,'place-order.html',{'form':form})

    def post(self,request,*args,**kwargs):
        cart_id=kwargs.get('cart_id')
        cart=Carts.objects.get(id=cart_id)
        user=request.user
        address=request.POST.get('address')
        email=request.POST.get('email')
        Orders.objects.create(user=user,cart=cart,address=address,email=email)
        send_mail("confirmation","order placed successfully!",settings.EMAIL_HOST_USER,[email])
        cart.status='order-placed'
        cart.save()
        return redirect('home')

class CartDeleteView(View):
    def get(self,request,*args,**kwargs):
        id=kwargs.get('id')
        data=Carts.objects.get(id=id)
        data.delete()
        return redirect('cartlist_view')


