# 📱 Cross-Platform Remote Dashboard

A project born out of curiosity to see if I could control my laptop hardware using nothing but a mobile browser and some Python "hands." This isn't a cloud-based app; it's a local network tool that bridges the gap between web protocols and Operating System internals.

## 🛠️ The Logic Behind the Build

The project is split into three distinct layers to ensure a clean separation of concerns:

1.  **The Interface (HTML/CSS/JS):** A minimal, mobile-responsive dashboard. It uses **Socket.io** to maintain a persistent, low-latency "pipe" to the laptop.
2.  **The Server (Node.js):** Acts as the "Ears" of the project. It listens for incoming WebSocket events and manages the handshake between the mobile device and the laptop.
3.  **The Executor (Python):** The "Hands." Since Python has deep access to OS-level libraries like **PyAutoGUI**, it handles the actual simulation of hardware keypresses (volume, screenshots, etc.).

## 🧠 Key Learnings

Building this helped me move past "copy-pasting" and forced me to understand:
* **WebSockets vs. HTTP:** Why real-time apps need a persistent connection instead of the standard request-response cycle.
* **Network Security:** Navigating Windows Firewalls, Ports (3000), and Local IP addressing to allow two devices to trust each other.
* **Inter-Process Communication:** How to use Node's `child_process` to trigger Python scripts with specific arguments.

## 🚀 Setup

1. **Install Dependencies:**
   ```bash
   npm install
   pip install pyautogui
2. **Run The Server:**
    ```bash
   node server.js
4. **Connect:**
   
   Find your laptop's local IPv4 (e.g., 192.168.1.8) and visit http://YOUR_IP:3000 on your phone.
   
   Note: For this to work, both the laptop and phone must be on the same Wi-Fi network, and the firewall must be configured to allow traffic on Port 3000.

_Developed by Viswas B Kurian as a practical study in Full-Stack Networking._
