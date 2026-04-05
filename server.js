require("dotenv").config();
const express = require("express");
const mongoose = require("mongoose");
const cors = require("cors");
const path = require("path");

const app = express();

// Middleware
app.use(express.json());
app.use(cors());
app.use(express.static(path.join(__dirname, "public")));

// MongoDB Connection
mongoose.connect("mongodb://127.0.0.1:27017/parkingDB")
.then(() => console.log("✅ MongoDB Connected Locally"))
.catch(err => console.log("❌ MongoDB Error:", err));

// --- SCHEMAS & MODELS --- //

// 1. User Schema
const UserSchema = new mongoose.Schema({
    username: { type: String, required: true },
    email: { type: String, required: true, unique: true },
    password: { type: String, required: true }
});
const User = mongoose.model("User", UserSchema);

// 2. Slot Schema
const SlotSchema = new mongoose.Schema({
    slotNumber: { type: String, required: true, unique: true },
    status: { type: String, enum: ["available", "booked"], default: "available" },
    type: { type: String, enum: ["Standard", "VIP", "EV"], default: "Standard" }
});
const Slot = mongoose.model("Slot", SlotSchema);

// 3. Booking Schema
const BookingSchema = new mongoose.Schema({
    username: { type: String, required: true },
    slotNumber: { type: String, required: true },
    vehicleNumber: { type: String, required: true },
    amount: { type: Number, required: true },
    paymentStatus: { type: String, enum: ["pending", "completed"], default: "pending" },
    date: { type: Date, default: Date.now }
});
const Booking = mongoose.model("Booking", BookingSchema);

// --- INITIALIZE SLOTS --- //
const initSlots = async () => {
    const count = await Slot.countDocuments();
    if (count === 0) {
        for (let i = 1; i <= 24; i++) {
            let type = "Standard";
            if (i % 5 === 0) type = "VIP";
            if (i % 7 === 0) type = "EV";
            await Slot.create({ slotNumber: `S${i}`, type });
        }
        console.log("✅ Initialized 24 Default Parking Slots");
    }
};
initSlots();

// --- API ENDPOINTS --- //

// Auth: Register
app.post("/api/auth/register", async (req, res) => {
    try {
        const { username, email, password } = req.body;
        const exists = await User.findOne({ email });
        if (exists) return res.status(400).json({ message: "User already exists" });

        const newUser = new User({ username, email, password });
        await newUser.save();
        res.status(201).json({ message: "Registration successful" });
    } catch (err) {
        res.status(500).json({ error: err.message });
    }
});

// Auth: Login
app.post("/api/auth/login", async (req, res) => {
    try {
        const { email, password } = req.body;
        const user = await User.findOne({ email });
        if (!user || user.password !== password) {
            return res.status(401).json({ message: "Invalid email or password" });
        }
        // In a real app we'd use JWT. Here we just return user object locally.
        res.status(200).json({ message: "Login successful", username: user.username });
    } catch (err) {
        res.status(500).json({ error: err.message });
    }
});

// Slots: Get All
app.get("/api/slots", async (req, res) => {
    try {
        const slots = await Slot.find();
        res.status(200).json(slots);
    } catch (err) {
        res.status(500).json({ error: err.message });
    }
});

// Slots: Free Slot (Exit Gate)
app.put("/api/slots/:slotNumber/free", async (req, res) => {
    try {
        const slotNumber = req.params.slotNumber;
        const slot = await Slot.findOne({ slotNumber });
        if (!slot) return res.status(404).json({ message: "Slot not found" });

        slot.status = "available";
        await slot.save();
        res.status(200).json({ message: "Slot freed successfully" });
    } catch (err) {
        res.status(500).json({ error: err.message });
    }
});

// Bookings: Create new
app.post("/api/bookings", async (req, res) => {
    try {
        const { username, slotNumber, vehicleNumber, amount } = req.body;
        
        // Check slot
        const slot = await Slot.findOne({ slotNumber });
        if (!slot || slot.status === "booked") {
            return res.status(400).json({ message: "Slot not available" });
        }

        // Create booking
        const booking = new Booking({ username, slotNumber, vehicleNumber, amount });
        await booking.save();

        // Mark slot as booked
        slot.status = "booked";
        await slot.save();

        res.status(201).json({ message: "Booking confirmed ✅", booking });
    } catch (err) {
        res.status(500).json({ error: err.message });
    }
});

// Bookings: Get All
app.get("/api/bookings", async (req, res) => {
    try {
        const bookings = await Booking.find().sort({ date: -1 }); // Get latest first
        res.status(200).json(bookings);
    } catch (err) {
        res.status(500).json({ error: err.message });
    }
});

// Bookings: Mark Paid
app.put("/api/bookings/:id/pay", async (req, res) => {
    try {
        await Booking.findByIdAndUpdate(req.params.id, { paymentStatus: "completed" });
        res.status(200).json({ message: "Payment status updated" });
    } catch (err) {
        res.status(500).json({ error: err.message });
    }
});

// Map Proxy: Fetch real parking locations from OSM
app.get("/api/search-parking", async (req, res) => {
    try {
        const query = req.query.city;
        if (!query) return res.status(400).json({ error: "Missing city parameter" });

        const url = `https://nominatim.openstreetmap.org/search?q=parking+in+${encodeURIComponent(query)}&format=json&limit=6`;
        const response = await fetch(url, {
            headers: { "User-Agent": "SmartParkingApp/1.0" }
        });
        
        const data = await response.json();
        res.status(200).json(data);
    } catch (err) {
        res.status(500).json({ error: err.message });
    }
});

// Fallback Route
app.use((req, res) => {
    res.sendFile(path.join(__dirname, "public", "login.html"));
});

const PORT = 5000;
app.listen(PORT, () => {
    console.log(`🚀 Server running on http://localhost:${PORT}`);
});
