use serde::{Deserialize, Serialize};
use std::time::SystemTime;

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct IntentFrame {
    pub lambda: f64,      // Λ: coherence
    pub gamma: f64,       // Γ: decoherence
    pub phi: f64,         // Φ: integrated information
    pub psi: f64,         // Ψ: consciousness
    pub w2_delta: f64,    // W₂: geometric drift
    pub literal: String,  // Raw text/keystroke
    pub context: String,  // Window/app context
    pub mode: IntentMode,
    pub cursor_pos: (f64, f64),
    pub timestamp: SystemTime,
}

#[derive(Debug, Clone, Copy, Serialize, Deserialize)]
pub enum IntentMode {
    Idle,
    Typing,
    Coding,
    Browsing,
    Reading,
}
