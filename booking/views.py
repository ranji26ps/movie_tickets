from django.shortcuts import render, redirect, get_object_or_404
from .models import Movie, TicketBooking, Theater

def movie_list(request):
    movies = Movie.objects.all()
    return render(request, 'movie_list.html', {'movies': movies})

def book_movie(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    theaters = Theater.objects.all()
    theater_data = []
    
    for theater in theaters:
        all_seat_numbers = [str(i) for i in range(1, theater.total_seats + 1)]
        bookings = TicketBooking.objects.filter(movie=movie, theater=theater)
        booked_seats_list = []
        for b in bookings:
            if b.selected_seats:
                booked_seats_list.extend(b.selected_seats.split(','))
        
        available_seats = [s for s in all_seat_numbers if s not in booked_seats_list]
        theater_data.append({
            'theater': theater,
            'all_seat_numbers': all_seat_numbers,
            'available_seats': available_seats
        })
    
    if request.method == "POST":
        name = request.POST.get('name')
        theater_id = request.POST.get('theater')
        selected_seats = request.POST.getlist('seats') 
        
        if theater_id and selected_seats:
            selected_theater = Theater.objects.get(id=theater_id)
            seats_string = ",".join(selected_seats)
            
            booking = TicketBooking.objects.create(
                movie=movie, 
                theater=selected_theater, 
                customer_name=name, 
                selected_seats=seats_string,
                tickets_count=len(selected_seats)
            )
            
            # തിരുത്തൽ: 'booking:' എന്നത് നീക്കം ചെയ്തു. 
            # ഇപ്പോൾ ഇത് 'booking_receipt' എന്ന URL name-നെ നേരിട്ട് വിളിക്കും.
            return redirect('booking_receipt', booking_id=booking.id)

    return render(request, 'book_movie.html', {
        'movie': movie, 
        'theater_data': theater_data
    })

def booking_receipt(request, booking_id):
    booking = get_object_or_404(TicketBooking, id=booking_id)
    total_price = booking.tickets_count * booking.movie.price
    return render(request, 'receipt.html', {'booking': booking, 'total': total_price})