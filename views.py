from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Q
from django.utils import timezone

from .models import Category, Book, Student, IssueBook
from .forms import CategoryForm, BookForm, StudentForm, IssueBookForm, UserRegisterForm


def is_admin(user):
    return user.is_staff or user.is_superuser


def home(request):
    books = Book.objects.select_related('category').all().order_by('-id')[:8]
    categories = Category.objects.all()[:6]
    return render(request, 'library_app/home.html', {
        'books': books,
        'categories': categories,
    })


def user_book_list(request):
    query = request.GET.get('q')
    books = Book.objects.select_related('category').all().order_by('-id')

    if query:
        books = books.filter(
            Q(title__icontains=query) |
            Q(author__icontains=query) |
            Q(category__name__icontains=query)
        )

    return render(request, 'library_app/user_book_list.html', {'books': books})


def user_book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return render(request, 'library_app/user_book_detail.html', {'book': book})


from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Q
from django.utils import timezone

from .models import Category, Book, Student, IssueBook
from .forms import CategoryForm, BookForm, StudentForm, IssueBookForm, UserRegisterForm


def is_admin(user):
    return user.is_staff or user.is_superuser

@login_required
def profile_view(request):
    student = get_object_or_404(Student, user=request.user)
    return render(request, 'library_app/profile.html', {'student': student})

def home(request):
    books = Book.objects.select_related('category').all().order_by('-id')[:8]
    categories = Category.objects.all()[:6]
    return render(request, 'library_app/home.html', {
        'books': books,
        'categories': categories,
    })


def user_book_list(request):
    query = request.GET.get('q')
    books = Book.objects.select_related('category').all().order_by('-id')

    if query:
        books = books.filter(
            Q(title__icontains=query) |
            Q(author__icontains=query) |
            Q(category__name__icontains=query)
        )

    return render(request, 'library_app/user_book_list.html', {'books': books})


def user_book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return render(request, 'library_app/user_book_detail.html', {'book': book})


def user_register(request):
    form = UserRegisterForm(request.POST or None)

    if request.method == 'POST':
        if form.is_valid():
            user = User.objects.create_user(
                username=form.cleaned_data['username'],
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password'],
                first_name=form.cleaned_data['first_name'],
                last_name=form.cleaned_data['last_name']
            )

            Student.objects.create(
                user=user,
                name=f"{form.cleaned_data['first_name']} {form.cleaned_data['last_name']}",
                email=form.cleaned_data['email'],
                phone=form.cleaned_data['phone'],
                roll_number=form.cleaned_data['roll_number'],
                department=form.cleaned_data['department']
            )

            messages.success(request, 'Registration successful! Please login.')
            return redirect('user_login')

        messages.error(request, 'Please correct the errors below.')

    return render(request, 'library_app/register.html', {'form': form})


def user_login(request):
    if request.user.is_authenticated and not is_admin(request.user):
        return redirect('my_books')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user and not is_admin(user):
            login(request, user)
            return redirect('my_books')
        messages.error(request, 'Invalid user credentials')

    return render(request, 'library_app/user_login.html')


def admin_login(request):
    if request.user.is_authenticated and is_admin(request.user):
        return redirect('dashboard')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user and is_admin(user):
            login(request, user)
            return redirect('dashboard')
        messages.error(request, 'Invalid admin credentials')

    return render(request, 'library_app/admin_login.html')


def logout_view(request):
    logout(request)
    return redirect('home')


@login_required
def my_books(request):
    student = get_object_or_404(Student, user=request.user)
    issues = IssueBook.objects.filter(student=student).select_related('book').order_by('-id')
    return render(request, 'library_app/my_books.html', {'issues': issues})


@user_passes_test(is_admin)
def dashboard(request):
    total_books = Book.objects.count()
    total_students = Student.objects.count()
    total_categories = Category.objects.count()
    issued_books = IssueBook.objects.filter(is_returned=False).count()
    recent_issues = IssueBook.objects.select_related('student', 'book').order_by('-id')[:5]

    context = {
        'total_books': total_books,
        'total_students': total_students,
        'total_categories': total_categories,
        'issued_books': issued_books,
        'recent_issues': recent_issues,
    }
    return render(request, 'library_app/dashboard.html', context)


# @user_passes_test(is_admin)
# def category_list(request):
#     categories = Category.objects.all().order_by('-id')
#     return render(request, 'library_app/category_list.html', {'categories': categories})


# @user_passes_test(is_admin)
# def category_create(request):
#     form = CategoryForm(request.POST or None)
#     if form.is_valid():
#         form.save()
#         messages.success(request, 'Category added successfully')
#         return redirect('category_list')
#     return render(request, 'library_app/category_form.html', {'form': form, 'title': 'Add Category'})


# @user_passes_test(is_admin)
# def category_edit(request, pk):
#     category = get_object_or_404(Category, pk=pk)
#     form = CategoryForm(request.POST or None, instance=category)
#     if form.is_valid():
#         form.save()
#         messages.success(request, 'Category updated successfully')
#         return redirect('category_list')
#     return render(request, 'library_app/category_form.html', {'form': form, 'title': 'Edit Category'})


# @user_passes_test(is_admin)
# def category_delete(request, pk):
#     category = get_object_or_404(Category, pk=pk)
#     category.delete()
#     messages.success(request, 'Category deleted successfully')
#     return redirect('category_list')


# @user_passes_test(is_admin)
# def book_list(request):
#     query = request.GET.get('q')
#     books = Book.objects.select_related('category').all().order_by('-id')

#     if query:
#         books = books.filter(
#             Q(title__icontains=query) |
#             Q(author__icontains=query) |
#             Q(isbn__icontains=query) |
#             Q(category__name__icontains=query)
#         )

#     return render(request, 'library_app/book_list.html', {'books': books})


# @user_passes_test(is_admin)
# def book_create(request):
#     form = BookForm(request.POST or None, request.FILES or None)
#     if form.is_valid():
#         form.save()
#         messages.success(request, 'Book added successfully')
#         return redirect('book_list')
#     return render(request, 'library_app/book_form.html', {'form': form, 'title': 'Add Book'})


# @user_passes_test(is_admin)
# def book_edit(request, pk):
#     book = get_object_or_404(Book, pk=pk)
#     form = BookForm(request.POST or None, request.FILES or None, instance=book)
#     if form.is_valid():
#         updated_book = form.save(commit=False)
#         if updated_book.quantity < updated_book.available_quantity:
#             updated_book.available_quantity = updated_book.quantity
#         updated_book.save()
#         messages.success(request, 'Book updated successfully')
#         return redirect('book_list')
#     return render(request, 'library_app/book_form.html', {'form': form, 'title': 'Edit Book'})


# @user_passes_test(is_admin)
# def book_delete(request, pk):
#     book = get_object_or_404(Book, pk=pk)
#     book.delete()
#     messages.success(request, 'Book deleted successfully')
#     return redirect('book_list')


# @user_passes_test(is_admin)
# def student_list(request):
#     students = Student.objects.all().order_by('-id')
#     return render(request, 'library_app/student_list.html', {'students': students})


# @user_passes_test(is_admin)
# def student_create(request):
#     form = StudentForm(request.POST or None)
#     if form.is_valid():
#         form.save()
#         messages.success(request, 'Student added successfully')
#         return redirect('student_list')
#     return render(request, 'library_app/student_form.html', {'form': form, 'title': 'Add Student'})


# @user_passes_test(is_admin)
# def student_edit(request, pk):
#     student = get_object_or_404(Student, pk=pk)
#     form = StudentForm(request.POST or None, instance=student)
#     if form.is_valid():
#         form.save()
#         messages.success(request, 'Student updated successfully')
#         return redirect('student_list')
#     return render(request, 'library_app/student_form.html', {'form': form, 'title': 'Edit Student'})


# @user_passes_test(is_admin)
# def student_delete(request, pk):
#     student = get_object_or_404(Student, pk=pk)
#     student.delete()
#     messages.success(request, 'Student deleted successfully')
#     return redirect('student_list')


# @user_passes_test(is_admin)
# def issue_list(request):
#     issues = IssueBook.objects.select_related('student', 'book').all().order_by('-id')
#     return render(request, 'library_app/issue_list.html', {'issues': issues})


# @user_passes_test(is_admin)
# def issue_book(request):
#     form = IssueBookForm(request.POST or None)
#     if form.is_valid():
#         issue = form.save(commit=False)
#         issue.book.available_quantity -= 1
#         issue.book.save()
#         issue.save()
#         messages.success(request, 'Book issued successfully')
#         return redirect('issue_list')
#     return render(request, 'library_app/issue_form.html', {'form': form, 'title': 'Issue Book'})


# @user_passes_test(is_admin)
# def return_book(request, pk):
#     issue = get_object_or_404(IssueBook, pk=pk)
#     if not issue.is_returned:
#         issue.is_returned = True
#         issue.return_date = timezone.now().date()
#         issue.book.available_quantity += 1
#         issue.book.save()
#         issue.save()
#         messages.success(request, 'Book returned successfully')
#     return redirect('issue_list')


def user_login(request):
    if request.user.is_authenticated and not is_admin(request.user):
        return redirect('my_books')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user and not is_admin(user):
            login(request, user)
            return redirect('my_books')
        messages.error(request, 'Invalid user credentials')

    return render(request, 'library_app/user_login.html')


def admin_login(request):
    if request.user.is_authenticated and is_admin(request.user):
        return redirect('dashboard')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user and is_admin(user):
            login(request, user)
            return redirect('dashboard')
        messages.error(request, 'Invalid admin credentials')

    return render(request, 'library_app/admin_login.html')


def logout_view(request):
    logout(request)
    return redirect('home')


@login_required
def my_books(request):
    student = get_object_or_404(Student, user=request.user)
    issues = IssueBook.objects.filter(student=student).select_related('book').order_by('-id')
    return render(request, 'library_app/my_books.html', {'issues': issues})


@user_passes_test(is_admin)
def dashboard(request):
    total_books = Book.objects.count()
    total_students = Student.objects.count()
    total_categories = Category.objects.count()
    issued_books = IssueBook.objects.filter(is_returned=False).count()
    recent_issues = IssueBook.objects.select_related('student', 'book').order_by('-id')[:5]

    context = {
        'total_books': total_books,
        'total_students': total_students,
        'total_categories': total_categories,
        'issued_books': issued_books,
        'recent_issues': recent_issues,
    }
    return render(request, 'library_app/dashboard.html', context)


@user_passes_test(is_admin)
def category_list(request):
    categories = Category.objects.all().order_by('-id')
    return render(request, 'library_app/category_list.html', {'categories': categories})


@user_passes_test(is_admin)
def category_create(request):
    form = CategoryForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Category added successfully')
        return redirect('category_list')
    return render(request, 'library_app/category_form.html', {'form': form, 'title': 'Add Category'})


@user_passes_test(is_admin)
def category_edit(request, pk):
    category = get_object_or_404(Category, pk=pk)
    form = CategoryForm(request.POST or None, instance=category)
    if form.is_valid():
        form.save()
        messages.success(request, 'Category updated successfully')
        return redirect('category_list')
    return render(request, 'library_app/category_form.html', {'form': form, 'title': 'Edit Category'})


@user_passes_test(is_admin)
def category_delete(request, pk):
    category = get_object_or_404(Category, pk=pk)
    category.delete()
    messages.success(request, 'Category deleted successfully')
    return redirect('category_list')


@user_passes_test(is_admin)
def book_list(request):
    query = request.GET.get('q')
    books = Book.objects.select_related('category').all().order_by('-id')

    if query:
        books = books.filter(
            Q(title__icontains=query) |
            Q(author__icontains=query) |
            Q(isbn__icontains=query) |
            Q(category__name__icontains=query)
        )

    return render(request, 'library_app/book_list.html', {'books': books})


@user_passes_test(is_admin)
def book_create(request):
    form = BookForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Book added successfully')
        return redirect('book_list')
    return render(request, 'library_app/book_form.html', {'form': form, 'title': 'Add Book'})


@user_passes_test(is_admin)
def book_edit(request, pk):
    book = get_object_or_404(Book, pk=pk)
    form = BookForm(request.POST or None, request.FILES or None, instance=book)
    if form.is_valid():
        updated_book = form.save(commit=False)
        if updated_book.quantity < updated_book.available_quantity:
            updated_book.available_quantity = updated_book.quantity
        updated_book.save()
        messages.success(request, 'Book updated successfully')
        return redirect('book_list')
    return render(request, 'library_app/book_form.html', {'form': form, 'title': 'Edit Book'})


@user_passes_test(is_admin)
def book_delete(request, pk):
    book = get_object_or_404(Book, pk=pk)
    book.delete()
    messages.success(request, 'Book deleted successfully')
    return redirect('book_list')


@user_passes_test(is_admin)
def student_list(request):
    students = Student.objects.all().order_by('-id')
    return render(request, 'library_app/student_list.html', {'students': students})


@user_passes_test(is_admin)
def student_create(request):
    form = StudentForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Student added successfully')
        return redirect('student_list')
    return render(request, 'library_app/student_form.html', {'form': form, 'title': 'Add Student'})


@user_passes_test(is_admin)
def student_edit(request, pk):
    student = get_object_or_404(Student, pk=pk)
    form = StudentForm(request.POST or None, instance=student)
    if form.is_valid():
        form.save()
        messages.success(request, 'Student updated successfully')
        return redirect('student_list')
    return render(request, 'library_app/student_form.html', {'form': form, 'title': 'Edit Student'})


@user_passes_test(is_admin)
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    student.delete()
    messages.success(request, 'Student deleted successfully')
    return redirect('student_list')


@user_passes_test(is_admin)
def issue_list(request):
    issues = IssueBook.objects.select_related('student', 'book').all().order_by('-id')
    return render(request, 'library_app/issue_list.html', {'issues': issues})


@user_passes_test(is_admin)
def issue_book(request):
    form = IssueBookForm(request.POST or None)
    if form.is_valid():
        issue = form.save(commit=False)
        issue.book.available_quantity -= 1
        issue.book.save()
        issue.save()
        messages.success(request, 'Book issued successfully')
        return redirect('issue_list')
    return render(request, 'library_app/issue_form.html', {'form': form, 'title': 'Issue Book'})


@user_passes_test(is_admin)
def return_book(request, pk):
    issue = get_object_or_404(IssueBook, pk=pk)
    if not issue.is_returned:
        issue.is_returned = True
        issue.return_date = timezone.now().date()
        issue.book.available_quantity += 1
        issue.book.save()
        issue.save()
        messages.success(request, 'Book returned successfully')
    return redirect('issue_list')