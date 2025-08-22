from django.shortcuts import render,redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout

from .models import Post, Category
from django.db.models import Count
from django.contrib.auth.decorators import login_required

# Create your views here.
def home(request):
    posts = Post.objects.order_by('-date_posted') # orders by the most recent
    last_post = posts.first() # last post
    third_to_last = posts[2] if len(posts) > 2 else None
    second_to_last = posts[1] if len(posts) > 1 else None

    politics = Post.objects.filter(category__name='politics').order_by('-date_posted')

    context = {
        "posts": posts,
        "last_post" : last_post,
        "second_to_last" : second_to_last,
        "third_to_last" : third_to_last,
        "politics" : politics,
        "categories" : Category.objects.annotate(post_count=Count('post')),
    }
    return render(request, 'blog/index.html', context)

def signup(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        password = request.POST.get('password')

        # check if username already exists
        if User.objects.filter(username=name).exists():
            messages.error(request, 'Username already exists, please choose another')
            return redirect('signup')
        
        # check if email already exists
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered, please choose another')
            return redirect('signup')

        # create and save the user
        newUser = User.objects.create_user(username=name, email=email, password=password)
        newUser.first_name = first_name
        newUser.last_name = last_name
        newUser.save()
        messages.success(request, 'Account created successfully!')

        return redirect('signin')
    
    return render(request, 'blog/signup.html')


def signin(request):
    if not request.user.is_authenticated and request.GET.get('next'):
        messages.error(request, "You need to login to access this page")


    if request.method == 'POST':
        form = request.POST
        name_or_email = form.get('name')
        password = form.get('password')

        # checking if the input is email or username
        user = None
        if '@' in name_or_email: 
            user = authenticate(request, username=User.objects.filter(email=name_or_email).first().username, password=password)
        else:
            user = authenticate(request, username=name_or_email, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, 'login successful')
            return redirect('home')
        else:
            messages.warning(request, 'invalid credentials')
            return redirect('signin')


    return render(request, 'blog/signin.html')


def single_post(request, id):
    context = {
        "post" : get_object_or_404(Post, id=id),
        "categories" : Category.objects.annotate(post_count=Count('post')),

    }
    return render(request, 'blog/single_post.html', context)
 
def signout(request):
    logout(request)
    messages.success(request, 'Logged out successfully')
    return redirect('signin')

@login_required
def user_home(request):
    user_posts = Post.objects.filter(author=request.user).order_by('-date_posted')
    totalposts= Post.objects.count
    context = {
        'user_posts' :user_posts,
        'totalposts' :totalposts
    }
    return render(request, "user/user.html", context)

@login_required
def create_post(request):
    if request.method == 'POST':
        title =  request.POST.get('title')
        content =  request.POST.get('content')
        image =  request.FILES.get('image')
        category_id =  request.POST.get('category') #gets selected category
        category =  Category.objects.get(id=category_id) #gets category object
        author = request.user

        new_post = Post(title=title, content=content, image=image, author=author, category=category)
        new_post.save()
        messages.success(request, "Post Created Successfully")

        return redirect('create_post')

    categories = Category.objects.all()
    return render(request, 'user/create_post.html', {'categories' : categories})

def delete_post(request,id):
    if request.method == 'POST':
        post = get_object_or_404(Post, id=id)
        post.delete()

        messages.success(request, 'Post Deleted')
        return redirect('user_home')
    
def update_post(request,id):
    post= get_object_or_404(Post, id=id)
    categories = Category.objects.all()

    if request.method == 'POST':
        title =  request.POST.get('title')
        content =  request.POST.get('content')
        new_image =  request.FILES.get('image')
        category_id =  request.POST.get('category') #gets selected category
        category =  Category.objects.get(id=category_id) #gets category object
        post.title = title
        post.content= content
        post.category = category

        if new_image:
            post.image = new_image

        post.save

        messages.success(request, "your post has been updated")
        return redirect("user_home")

    return render(request, "user/update_post.html", {'post':post, 'categories': categories})