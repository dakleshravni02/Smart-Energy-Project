const express = require('express');
const mysql = require('mysql2');
const bcrypt = require('bcryptjs');
const bodyParser = require('body-parser');
const cors = require('cors');

const app = express();
app.use(cors());
app.use(bodyParser.json());

//  MySQL Connection
const db = mysql.createConnection({
  host: 'localhost',
  user: 'root',      // your MySQL username
  password: 'sashru@12345',      // your MySQL password
  database: 'smart_energy_db'
});

db.connect(err => {
  if (err) throw err;
  console.log(' MySQL Connected...');
});

// serve everything inside "src/pages" as static files
app.use(express.static(__dirname + '/src/pages'));


// Signup route
app.post('/signup', (req, res) => {
  const { name, email, password } = req.body;
  const hashedPassword = bcrypt.hashSync(password, 10);

  db.query(
    "INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)",
    [name, email, hashedPassword],
    (err, result) => {
      if (err) return res.status(400).json({ error: err });
      res.json({ message: "Signup successful!" });
    }
  );
});

// Login route
app.post('/login', (req, res) => {
  const { email, password } = req.body;

  db.query("SELECT * FROM users WHERE email = ?", [email], (err, results) => {
    if (err) return res.status(500).json({ error: err });
    if (results.length === 0) return res.status(400).json({ message: "User not found" });

    const user = results[0];
    const isPasswordValid = bcrypt.compareSync(password, user.password_hash);

    if (!isPasswordValid) {
      return res.status(401).json({ message: "Invalid credentials" });
    }

    res.json({ message: "Login successful", user });
  });
});

// Start server
app.listen(5000, () => {
  console.log("🚀 Server running on port 5000");
});

