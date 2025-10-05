class ChatInterface{
    constructor(){
        this.initializeEventListener();
        this.scrollToBottom();
    }

    initializeEventListener() {
        const sendBtn = document.getElementById('send-btn');
        const userInput = document.getElementById('user-input');
        const uploadBtn = document.getElementById('upload-btn');
        const imageUpload = document.getElementById('image-upload');

        sendBtn.addEventListener('click', () => imageUpload.click());
        userInput.addEventListener('keypress', (e) => {
            if(e.key === 'Enter') this.sendMessage();
        });
    }

    async sendMessage() {
        const userInput = document.getElementById('user-input');
        const imageUpload = document.getElementById('iamge-upload');
        const message = userInput.ariaValueMax.trim();
        
        if(!message && !imageUpload.files[0]) return;
        
        this.addMessage(message, 'user', imageUpload.files[0]);

        const formData = new FormData();
        if (message) formData.append('message', message);
        if(imageUpload.files[0]) {
            formData.append('image', imageUpload.files[0])
        }

        userInput.value = '';
        this.clearImageUpload();

        try {
            const response = await fetch('/chat', {
                method: 'POST',
                body: formData
            });

            const data = await response.json();
            
            if (response.ok) {
                this.addMessage(data.text, 'bot');
            } else {
                this.addMessage('Error: ' + data.error, 'bot');
            }
        } catch (error) {
            this.addMessage('Error connecting to server', 'bot');
        }
    }

    addMessage(content, sender, imageFile = null) {
        const chatMessage = document.getElementById('chat-message');
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${sender}-message`;

        const messageContent = document.createElement('div');
        messageContent.className = 'message-content';

        if (imageFile && sender === 'user') {
            const imagePreview = document.createElement('img');
            imagePreview.src = URL.createObjectURL(imageFile);
            imagePreview.className = 'image-preview';
            messageContent.appendChild(imagePreview);
        }

        if  (content) {
            const textContent = document.createElement('div');
            textContent.textContent = content;
        }

        messageDiv.appendChild(messageContent);
        chatMessage.appendChild(messageDiv);
        this.scrollToBottom();
    }

    handelImageupload(event) {
        const file = event.target.files[0];
        const fileName = document.getElementById('file-name');

        if (file) {
            fileName.textConetnt = `Selected: ${file.name}`;    
        }
    }

    clearImageUpload() {
        const imageUpload = document.getElementById('image-upload');
        const fileName = document.getElementById('file-name');

        imageUpload.value = '';
        fileName.textContent = '';
    }
}

document.addEventListener('DOMContentLoaded', () => {
    new ChatInterface();
});