const mongoose = require("mongoose");
const SlotSchema = new mongoose.Schema({
    slotNumber: { type: String, required: true, unique: true },
    status: { type: String, enum: ["available", "booked"], default: "available" }
});
const Slot = mongoose.model("Slot", SlotSchema);

mongoose.connect("mongodb://127.0.0.1:27017/parkingDB")
.then(async () => {
    let slot = await Slot.findOne({ slotNumber: "S1" });
    if(slot) {
        slot.status = "available";
        await slot.save();
        console.log("Slot S1 forcefully freed directly via DB!");
    } else {
        console.log("S1 not found in DB.");
    }
    process.exit(0);
})
.catch(err => { console.error(err); process.exit(1); });
