from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login, logout
from django.contrib.auth.decorators import login_required
from .models import *
from django.contrib import messages



#--------------------dashboard------------------

def dashboardpage(request):
    data=ProductModel.objects.all()
    cont={'data':data}
    return render(request, 'pages/dashboard.html',cont)






#--------------------Dashboard------------------

def RegPage(request):
    if request.method == 'POST':
        user_type = request.POST.get('user_type')
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        con_password = request.POST.get('con_password')

        user_exist= UserModel.objects.filter(username=username)
        email_exist= UserModel.objects.filter(email=email)

        if user_exist or email_exist:
            messages.error(request, "User or Email already exists. Try again")
            return redirect('login')
        if password == con_password:
            UserModel.objects.create_user(
                user_type=user_type,
                username=username,
                email=email,
                password=password,
            )
            messages.success(request, "Registration Successful. Please login now")
            return redirect("login")            
        
    return render(request, 'auth/registration.html')   



def LoginPage(request):
    if request.method == 'POST':        
        username = request.POST.get('username')        
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            messages.success(request, "Login Successfully")
            return redirect('dashboard')
    return render(request, 'auth/login.html')

def LogoutPage(request):
    logout(request)
    messages.warning(request, "Login Again!!")
    return redirect("dashboard")



#--------------------Category------------------
@login_required
def categoryPage(request):
    if request.method == 'POST':        
        name = request.POST.get('name')

        cate_exist= CategoryModel.objects.filter(name=name)

        if cate_exist:
            return redirect('addProduct')
        else:
            CategoryModel.objects.create(
                name=name
            )
            messages.success(request, "Category Added Successfully")
            return redirect('addCategory')
    return render(request, 'pages/addCategory.html')



#--------------------Category------------------

@login_required
def ProductPage(request):
    data= CategoryModel.objects.all()
    if request.method == 'POST':
        name = request.POST.get('name')
        category = request.POST.get('category')
        price = request.POST.get('price')
        description = request.POST.get('description')
        image = request.FILES.get('image')

        ProductModel.objects.create(
            name=name,
            category_id=category,
            price=price,
            description=description,
            image=image
        )
        messages.success(request, "Product Added Successfully")
        return redirect("dashboard")
    cont={'data':data}     
        
    return render(request, 'pages/addProduct.html', cont)


@login_required
def EditProductPage(request,id):
    data= ProductModel.objects.get(id=id)
    cdata=CategoryModel.objects.all()
    if request.method == 'POST':
        data.name = request.POST.get('name')        
        data.price = request.POST.get('price')
        data.description = request.POST.get('description')
        

        if request.POST.get('category'):
            data.category_id = request.POST.get('category')
        if request.FILES.get('image'):
            data.image = request.FILES.get('image')
        data.save()
        messages.success(request, "Product Updated")        
        return redirect("dashboard")
    cont={'data':data, 'cdata':cdata} 
        
    return render(request, 'pages/editProduct.html', cont)


def DeleteProductPage(request,id):
    ProductModel.objects.get(id=id).delete()
    messages.warning(request, "Product Deleted")
    return redirect('dashboard')



#--------------------Order------------------
@login_required
def viewProduct(request,id):
    pdata=ProductModel.objects.get(id=id)
    if request.method == 'POST':
        quantity=int(request.POST.get('quantity'))
        total = pdata.price*quantity

        OrderModel.objects.create(
            user=request.user,
            product=pdata,
            quantity=quantity,
            status='Pending',
            total=total
        )
        messages.success(request, "Thanks for choosing us.")
        return redirect('orderlist')
    cont={'data': pdata}
    return render(request, 'pages/viewProduct.html', cont)

@login_required
def OrderListPage(request):
    if request.user.user_type == "admin":
        data=OrderModel.objects.all().order_by('user')
    else:
        data=OrderModel.objects.filter(user=request.user)
    
    cont={'data': data,}
    return render(request, 'pages/orderlist.html' , cont)

def DeleteOrderPage(request,id):
    OrderModel.objects.get(id=id).delete()
    messages.warning(request, "Order Deleted!!!")
    return redirect('orderlist')




def p_statusPage(request, id):
    data=OrderModel.objects.get(id=id)
    if data:
        data.status = 'Procesing'
        data.save()
    return redirect('orderlist')

def c_statusPage(request, id):
    data=OrderModel.objects.get(id=id)
    if data:
        data.status = 'Completed'
        data.save()
    return redirect('orderlist')

def ca_statusPage(request, id):
    data=OrderModel.objects.get(id=id)
    if data:
        data.status = 'Cancel'
        data.save()
    return redirect('orderlist')

# Create your views here.
