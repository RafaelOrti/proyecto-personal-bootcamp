import mongoose from "mongoose";

export async function connectDB(): Promise<typeof mongoose> {
  const uri = process.env.MONGO_URI ?? "mongodb://localhost:27018/forja";
  try {
    const conn = await mongoose.connect(uri);
    console.log(`[db] Conectado a MongoDB: ${uri}`);
    return conn;
  } catch (err) {
    console.error("[db] Error conectando a MongoDB:", err);
    throw err;
  }
}
