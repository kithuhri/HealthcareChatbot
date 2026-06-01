// Healthcare Chatbot JavaScript

// Initialize
document.addEventListener('DOMContentLoaded', function() {
    loadChatHistory();
    loadDarkMode();
    setupEventListeners();
    scrollToBottom();
});

// Setup Event Listeners
function setupEventListeners() {
    const darkModeToggle = document.getElementById('darkModeToggle');
    if (darkModeToggle) {
        darkModeToggle.addEventListener('click', toggleDarkMode);
    }
    
    const chatForm = document.getElementById('chatForm');
    if (chatForm) {
        chatForm.addEventListener('submit', sendMessageForm);
    }
    
    const userInput = document.getElementById('userInput');
    if (userInput) {
        userInput.addEventListener('keypress', function(e) {
            if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                sendMessageForm(e);
            }
        });
    }
}

// Send Message Function
function sendMessageForm(event) {
    if (event) {
        event.preventDefault();
    }
    
    const userInput = document.getElementById('userInput');
    const message = userInput.value.trim();
    
    if (!message) {
        alert('Please enter a message');
        return;
    }
    
    sendMessage(message);
    userInput.value = '';
    userInput.focus();
}

// Send Message to Backend
function sendMessage(message) {
    // Display user message
    displayMessage(message, 'user');
    
    // Show typing indicator
    showTypingIndicator();
    
    // Disable send button
    const sendBtn = document.getElementById('sendBtn');
    if (sendBtn) {
        sendBtn.disabled = true;
    }
    
    // Send to backend
    fetch('/api/chat', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ message: message })
    })
    .then(response => response.json())
    .then(data => {
        removeTypingIndicator();
        
        if (data.success) {
            // Display bot response
            displayMessage(data.response, 'bot', data.timestamp);
            scrollToBottom();
        } else {
            displayMessage('Sorry, I encountered an error: ' + (data.error || 'Unknown error'), 'bot');
        }
        
        // Enable send button
        if (sendBtn) {
            sendBtn.disabled = false;
        }
    })
    .catch(error => {
        console.error('Error:', error);
        removeTypingIndicator();
        displayMessage('Sorry, I encountered an error. Please try again.', 'bot');
        
        // Enable send button
        if (sendBtn) {
            sendBtn.disabled = false;
        }
    });
}

// Display Message in Chat
function displayMessage(message, sender, timestamp = '') {
    const chatMessages = document.getElementById('chatMessages');
    if (!chatMessages) return;
    
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${sender}-message`;
    
    const avatarDiv = document.createElement('div');
    avatarDiv.className = 'message-avatar';
    
    if (sender === 'user') {
        avatarDiv.innerHTML = '<i class="fas fa-user"></i>';
    } else {
        avatarDiv.innerHTML = '<i class="fas fa-robot"></i>';
    }
    
    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';
    
    // Parse message for HTML if it's from bot
    if (sender === 'bot') {
        contentDiv.innerHTML = message;
    } else {
        contentDiv.textContent = message;
    }
    
    messageDiv.appendChild(avatarDiv);
    messageDiv.appendChild(contentDiv);
    
    chatMessages.appendChild(messageDiv);
    
    // Add animation
    messageDiv.style.animation = 'slideIn 0.3s ease-in-out';
}

// Typing Indicator
function showTypingIndicator() {
    const chatMessages = document.getElementById('chatMessages');
    if (!chatMessages) return;
    
    const typingDiv = document.createElement('div');
    typingDiv.id = 'typingIndicator';
    typingDiv.className = 'message bot-message';
    
    const avatarDiv = document.createElement('div');
    avatarDiv.className = 'message-avatar';
    avatarDiv.innerHTML = '<i class="fas fa-robot"></i>';
    
    const contentDiv = document.createElement('div');
    contentDiv.className = 'typing-indicator';
    contentDiv.innerHTML = '<span></span><span></span><span></span>';
    
    typingDiv.appendChild(avatarDiv);
    typingDiv.appendChild(contentDiv);
    
    chatMessages.appendChild(typingDiv);
    scrollToBottom();
}

function removeTypingIndicator() {
    const typingIndicator = document.getElementById('typingIndicator');
    if (typingIndicator) {
        typingIndicator.remove();
    }
}

// Scroll to Bottom
function scrollToBottom() {
    const chatMessages = document.getElementById('chatMessages');
    if (chatMessages) {
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }
}

// Load Chat History
function loadChatHistory() {
    fetch('/api/history')
        .then(response => response.json())
        .then(data => {
            if (data.success && data.history) {
                const chatMessages = document.getElementById('chatMessages');
                if (chatMessages) {
                    // Clear default message
                    const messages = chatMessages.querySelectorAll('.message');
                    if (messages.length === 1) {
                        chatMessages.innerHTML = '';
                    }
                    
                    // Load history
                    data.history.forEach(item => {
                        displayMessage(item.query, 'user', item.timestamp);
                        displayMessage(item.response, 'bot', item.timestamp);
                    });
                    
                    scrollToBottom();
                }
            }
        })
        .catch(error => console.error('Error loading history:', error));
}

// Clear Chat History
function clearChatHistory() {
    if (!confirm('Are you sure you want to clear all chat history? This cannot be undone.')) {
        return;
    }
    
    fetch('/api/history/clear', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        }
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            const chatMessages = document.getElementById('chatMessages');
            if (chatMessages) {
                chatMessages.innerHTML = `
                    <div class="message bot-message">
                        <div class="message-avatar">
                            <i class="fas fa-robot"></i>
                        </div>
                        <div class="message-content">
                            <p>👋 Chat history has been cleared. How can I help you today?</p>
                        </div>
                    </div>
                `;
            }
            alert('Chat history cleared successfully!');
        } else {
            alert('Error: ' + data.error);
        }
    })
    .catch(error => {
        console.error('Error:', error);
        alert('Failed to clear chat history');
    });
}

// BMI Calculator Functions
function showBMICalculator() {
    const bmiCalculator = document.getElementById('bmiCalculator');
    if (bmiCalculator) {
        bmiCalculator.style.display = 'flex';
        document.body.style.overflow = 'hidden';
    }
}

function closeBMICalculator() {
    const bmiCalculator = document.getElementById('bmiCalculator');
    if (bmiCalculator) {
        bmiCalculator.style.display = 'none';
        document.body.style.overflow = 'auto';
    }
}

function calculateBMI() {
    const weight = parseFloat(document.getElementById('bmiWeight').value);
    const height = parseFloat(document.getElementById('bmiHeight').value);
    
    if (!weight || !height || weight <= 0 || height <= 0) {
        alert('Please enter valid weight and height values');
        return;
    }
    
    fetch('/api/bmi/calculate', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ weight: weight, height: height })
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            let categoryColor = '';
            if (data.category === 'Underweight') categoryColor = 'info';
            else if (data.category === 'Normal weight') categoryColor = 'success';
            else if (data.category === 'Overweight') categoryColor = 'warning';
            else if (data.category === 'Obese') categoryColor = 'danger';
            
            const resultDiv = document.getElementById('bmiResult');
            resultDiv.innerHTML = `
                <div class="alert alert-${categoryColor}">
                    <strong>BMI:</strong> ${data.bmi}<br>
                    <strong>Category:</strong> ${data.category}<br>
                    <strong>Recommendation:</strong> ${data.advice}
                </div>
            `;
            
            // Also send as message
            const message = `BMI Results:\nWeight: ${weight} kg\nHeight: ${height} cm\nBMI: ${data.bmi}\nCategory: ${data.category}\n\nAdvice: ${data.advice}`;
            displayMessage(message, 'bot');
            scrollToBottom();
        } else {
            alert('Error: ' + data.error);
        }
    })
    .catch(error => {
        console.error('Error:', error);
        alert('Failed to calculate BMI');
    });
}

// Dark Mode Toggle
function toggleDarkMode() {
    const body = document.body;
    body.classList.toggle('dark-mode');
    
    const isDarkMode = body.classList.contains('dark-mode');
    localStorage.setItem('darkMode', isDarkMode);
    
    // Update icon
    const darkModeToggle = document.getElementById('darkModeToggle');
    if (darkModeToggle) {
        if (isDarkMode) {
            darkModeToggle.innerHTML = '<i class="fas fa-sun"></i> Light Mode';
        } else {
            darkModeToggle.innerHTML = '<i class="fas fa-moon"></i> Dark Mode';
        }
    }
}

function loadDarkMode() {
    const isDarkMode = localStorage.getItem('darkMode') === 'true';
    const body = document.body;
    const darkModeToggle = document.getElementById('darkModeToggle');
    
    if (isDarkMode) {
        body.classList.add('dark-mode');
        if (darkModeToggle) {
            darkModeToggle.innerHTML = '<i class="fas fa-sun"></i> Light Mode';
        }
    } else {
        body.classList.remove('dark-mode');
        if (darkModeToggle) {
            darkModeToggle.innerHTML = '<i class="fas fa-moon"></i> Dark Mode';
        }
    }
}

// Quick Message Buttons
function sendQuickMessage(message) {
    const userInput = document.getElementById('userInput');
    if (userInput) {
        userInput.value = message;
    }
    sendMessage(message);
}

// Modal Click Outside to Close
document.addEventListener('click', function(event) {
    const bmiCalculator = document.getElementById('bmiCalculator');
    if (bmiCalculator && event.target === bmiCalculator) {
        closeBMICalculator();
    }
});

// Keyboard Shortcut
document.addEventListener('keydown', function(e) {
    // Close BMI calculator with Escape
    if (e.key === 'Escape') {
        closeBMICalculator();
    }
});

// Prevent form default behavior
document.querySelectorAll('form').forEach(form => {
    form.addEventListener('submit', function(e) {
        if (!this.id || this.id !== 'chatForm') {
            // Allow default for other forms
        }
    });
});

// Load reminders on reminder page
function loadReminders() {
    fetch('/api/reminders/get')
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                const remindersList = document.getElementById('remindersList');
                if (remindersList && data.reminders.length > 0) {
                    remindersList.innerHTML = '';
                    data.reminders.forEach(reminder => {
                        const reminderItem = document.createElement('div');
                        reminderItem.className = 'reminder-item';
                        reminderItem.innerHTML = `
                            <div class="reminder-info">
                                <h6 class="reminder-medicine">
                                    <i class="fas fa-pills"></i> ${reminder.medicine}
                                </h6>
                                <p class="reminder-details">
                                    <strong>Time:</strong> ${reminder.time}
                                    ${reminder.dosage ? `| <strong>Dosage:</strong> ${reminder.dosage}` : ''}
                                </p>
                                ${reminder.notes ? `<p class="reminder-notes"><strong>Notes:</strong> ${reminder.notes}</p>` : ''}
                            </div>
                            <button class="btn btn-sm btn-danger" onclick="deleteReminder(${reminder.id})">
                                <i class="fas fa-trash"></i> Delete
                            </button>
                        `;
                        remindersList.appendChild(reminderItem);
                    });
                }
            }
        })
        .catch(error => console.error('Error loading reminders:', error));
}

// Responsive adjustments
window.addEventListener('resize', function() {
    scrollToBottom();
});

// Prevent accidental navigation
window.addEventListener('beforeunload', function(e) {
    const chatMessages = document.getElementById('chatMessages');
    if (chatMessages && chatMessages.children.length > 1) {
        // Optional: warn user about unsaved chat
        // e.preventDefault();
        // e.returnValue = '';
    }
});

// Console log on load
console.log('🏥 Healthcare Chatbot Loaded Successfully');
console.log('Version: 1.0');
console.log('Disclaimer: This chatbot provides information only and cannot replace professional medical advice.');
