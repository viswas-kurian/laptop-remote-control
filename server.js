const express = require('express');
const http = require('http');
const { Server } = require('socket.io');
const { exec } = require('child_process'); // This is the "Bridge" to Python

const app = express();
const server = http.createServer(app);
const io = new Server(server);

// 1. Tell the server to show us the 'index.html' file when we visit the IP
app.get('/', (req, res) => {
    res.sendFile(__dirname + '/index.html');
});

// 2. The WebSocket Logic: Listen for connections
io.on('connection', (socket) => {
    console.log('A phone/browser has connected!');

    // Listen for a custom message called 'remote-command'
    socket.on('remote-command', (cmd) => {
        console.log('Command received:', cmd);

        // 3. The Bridge: Run the Python script with the command as an argument
        // This is exactly like you typing "python remote.py volume_up" in the terminal
        exec(`python remote.py ${cmd}`, (error, stdout, stderr) => {
            if (error) {
                // Send an error message back to the phone
                socket.emit('status-update', { msg: "Error!", color: "red" });
                return;
            }
            // Send a success message back to the phone
            socket.emit('status-update', { msg: `Success: ${cmd}`, color: "#4CAF50" });
        });
    });

    socket.on('disconnect', () => {
        console.log('User disconnected');
    });
});

// 4. Start the server on Port 3000
server.listen(3000, '0.0.0.0', () => {
    console.log('Server is running on http://localhost:3000');
    console.log('Check your local IP to connect from your phone!');
});