# 🛩️ FlySky Reservations

A modern, professional flight booking and reservation management system built with Python and Tkinter.

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![GUI](https://img.shields.io/badge/GUI-Tkinter-orange.svg)

## ✈️ Overview

FlySky Reservations is a comprehensive desktop application for managing flight bookings and reservations. It features a modern, airline-industry inspired interface with professional styling and intuitive user experience.

## 🌟 Features

### 🎯 Core Functionality
- **Flight Booking**: Create new flight reservations with passenger details
- **Reservation Management**: View, edit, and cancel existing bookings
- **Database Storage**: SQLite database for reliable data persistence
- **User-Friendly Interface**: Modern card-based design with professional styling

### 🎨 User Interface
- **Modern Design**: FlySky blue color scheme with professional styling
- **Navigation Bar**: Top navigation with logo and menu items
- **Card-Based Layout**: Clean, organized interface elements
- **Interactive Elements**: Hover effects and visual feedback
- **Responsive Design**: Proper scaling and layout management

### 📊 Data Management
- **SQLite Database**: Built-in database for storing reservations
- **Data Validation**: Input validation for dates and required fields
- **Error Handling**: Comprehensive error messages and user feedback
- **Data Persistence**: Automatic saving and loading of reservations

## 🚀 Getting Started

### Prerequisites

- **Python 3.7 or higher**
- **tkinter** (usually included with Python installation)
- **sqlite3** (built-in with Python)

### Installation

1. **Clone or download the project files**
   ```bash
   # If using git
   git clone <repository-url>
   cd flysky-reservations
   
   # Or simply download the files to a folder
   ```

2. **Install dependencies** (if any additional packages are needed)
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python main.py
   ```

### 📁 Project Structure

```
flysky-reservations/
├── main.py                 # Main application entry point
├── home.py                 # Home page with welcome and navigation cards
├── booking.py              # Flight booking form and functionality
├── reservations.py         # Reservations list and management
├── edit_reservation.py     # Edit existing reservations
├── database.py             # Database operations and setup
├── flights.db              # SQLite database file (created automatically)
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## 💻 Usage Guide

### 🏠 Home Page
- Welcome screen with system overview
- Two main action cards:
  - **Book a Flight**: Navigate to booking form
  - **View Reservations**: Access your bookings

### ✈️ Booking a Flight
1. Click "Book a Flight" from the home page
2. Fill in the required information:
   - Full Name
   - Flight Number
   - Departure City
   - Destination City
   - Travel Date (YYYY-MM-DD format)
   - Seat Number
3. Click "Confirm Booking" to save your reservation
4. Receive confirmation with booking ID

### 📋 Managing Reservations
1. Click "View Reservations" from the home page
2. View all your bookings in a table format
3. Select a booking to:
   - **Edit**: Modify booking details
   - **Cancel**: Remove the booking
   - **Refresh**: Update the list

### ✏️ Editing Reservations
1. From the reservations list, select a booking and click "Edit Booking"
2. Modify any field in the form
3. Click "Update Booking" to save changes
4. Return to reservations list with updated information

## 🎨 Design Features

### Color Scheme
- **Primary Blue**: `#2563EB` (FlySky main blue)
- **Light Blue**: `#DBEAFE` (backgrounds and accents)
- **White**: `#FFFFFF` (cards and forms)
- **Text**: Professional dark grays for readability

### UI Elements
- **Navigation Bar**: Top bar with logo and menu items
- **Cards**: Clean white cards with subtle borders
- **Buttons**: Professional styling with hover effects
- **Forms**: Organized input fields with clear labels
- **Tables**: Structured data display with scrollbars

## 🛠️ Technical Details

### Architecture
- **MVC Pattern**: Separation of UI, business logic, and data
- **Modular Design**: Each page is a separate module
- **Event-Driven**: Tkinter event handling for user interactions

### Database Schema
```sql
CREATE TABLE reservations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    flight_number TEXT,
    departure TEXT,
    destination TEXT,
    date TEXT,
    seat_number TEXT
);
```

### Key Components
- **App Class**: Main application controller
- **Page Classes**: Individual page implementations
- **ColorTheme**: Centralized styling and colors
- **Database Module**: SQLite operations

## 🔧 Customization

### Adding New Features
1. Create new page class inheriting from `tk.Frame`
2. Add navigation item in `main.py`
3. Update routing in the controller
4. Follow existing design patterns

### Modifying Colors
Edit the `ColorTheme` class in any file to change:
- Primary colors
- Background colors
- Text colors
- Button colors

### Database Changes
Modify `database.py` to:
- Add new tables
- Change schema
- Add new operations

## 🐛 Troubleshooting

### Common Issues

**Application won't start**
- Ensure Python 3.7+ is installed
- Check that tkinter is available
- Verify all files are in the same directory

**Database errors**
- Delete `flights.db` to reset database
- Check file permissions
- Ensure SQLite3 is available

**Display issues**
- Try different screen resolutions
- Check system font availability
- Verify tkinter installation

### Error Messages
- **"Full name cannot be empty"**: Fill in the passenger name field
- **"Please enter date in YYYY-MM-DD format"**: Use correct date format
- **"Please select a booking first"**: Select a row in the reservations table

## 📝 Development

### Code Style
- Follow PEP 8 guidelines
- Use descriptive variable names
- Add comments for complex logic
- Maintain consistent indentation

### Testing
```bash
# Run the application
python main.py

# Test different scenarios:
# 1. Create new booking
# 2. Edit existing booking
# 3. Cancel booking
# 4. Navigate between pages
```

## 🚀 Future Enhancements

### Potential Features
- **User Authentication**: Login system for multiple users
- **Flight Search**: Integration with flight APIs
- **PDF Reports**: Generate booking confirmations
- **Email Notifications**: Send booking confirmations
- **Multi-language Support**: Multiple language options
- **Advanced Filtering**: Search and filter reservations
- **Data Export**: Export reservations to CSV/Excel

### Technical Improvements
- **Database Migrations**: Version control for schema changes
- **Configuration File**: External settings management
- **Logging**: Application logging for debugging
- **Unit Tests**: Comprehensive test coverage
- **CI/CD**: Automated testing and deployment

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👨‍💻 Author

Created with ❤️ for modern flight reservation management.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

### How to Contribute
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📞 Support

For support, questions, or feature requests, please open an issue in the repository.

---

**FlySky Reservations** - Making flight booking simple and professional! ✈️
