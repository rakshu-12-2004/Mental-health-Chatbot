document.addEventListener('DOMContentLoaded', function() {
    const moodInput = document.getElementById('mood-input');
    const chatButton = document.getElementById('chat-button');
    const chatOutput = document.getElementById('chat-output');

    chatButton.addEventListener('click', function() {
        const userMood = moodInput.value;
        if (userMood) {
            analyzeMood(userMood);
        } else {
            alert('Please enter your mood.');
        }
    });

    function analyzeMood(mood) {
        // Simulate an NLP mood analysis
        let response;
        switch (mood.toLowerCase()) {
            case 'happy':
                response = "That's great to hear! Keep up the positive vibes!";
                break;
            case 'sad':
                response = "I'm sorry to hear that. It's okay to feel sad sometimes.";
                break;
            case 'anxious':
                response = "Take a deep breath. It's important to relax.";
                break;
            case 'angry':
                response = "It's okay to feel angry. Let's talk about it.";
                break;
            default:
                response = "Thanks for sharing your mood!";
        }
        displayResponse(response);
    }

    function displayResponse(response) {
        const responseElement = document.createElement('div');
        responseElement.classList.add('chat-response');
        responseElement.textContent = response;
        chatOutput.appendChild(responseElement);
        moodInput.value = ''; // Clear input after sending
    }
});