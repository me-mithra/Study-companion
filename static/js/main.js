let timerInterval;
let startTime;
let elapsedTime = 0;
let isRunning = false;

function toggleTimer() {
    const btn = document.getElementById('timer-btn');

    if (isRunning) {
        // Stop
        clearInterval(timerInterval);
        btn.textContent = "Start Study";
        btn.style.background = "var(--primary-color)";
        isRunning = false;

        // Log session
        logSession(Math.round(elapsedTime / 60)); // Log in minutes
        elapsedTime = 0;
        updateDisplay();
    } else {
        // Start
        startTime = Date.now() - (elapsedTime * 1000);
        timerInterval = setInterval(() => {
            elapsedTime = Math.floor((Date.now() - startTime) / 1000);
            updateDisplay();
        }, 1000);
        btn.textContent = "Stop & Save";
        btn.style.background = "#e74c3c"; // Red for stop
        isRunning = true;
    }
}

function updateDisplay() {
    const hours = Math.floor(elapsedTime / 3600);
    const minutes = Math.floor((elapsedTime % 3600) / 60);
    const seconds = elapsedTime % 60;

    document.getElementById('timer-display').textContent =
        `${pad(hours)}:${pad(minutes)}:${pad(seconds)}`;
}

function pad(num) {
    return num.toString().padStart(2, '0');
}

async function logSession(minutes) {
    if (minutes < 1) return; // Don't log tiny sessions

    try {
        const response = await fetch('/log_session', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ duration: minutes, subject: 'Self Study' })
        });

        if (response.ok) {
            alert(`Great job! Logged ${minutes} minutes.`);
            // Optionally reload if on About page
            if (window.location.pathname === '/about') {
                window.location.reload();
            }
        }
    } catch (error) {
        console.error('Error logging session:', error);
    }
}

// Highlight active nav link
document.addEventListener('DOMContentLoaded', () => {
    const links = document.querySelectorAll('.nav-link');
    links.forEach(link => {
        if (link.href === window.location.href) {
            link.classList.add('active');
        }
    });
});
