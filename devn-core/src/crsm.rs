use serde::{Deserialize, Serialize};

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct CRSMState {
    pub c: f64,      // Coherence
    pub r: f64,      // Resonance
    pub s: f64,      // Stability
    pub m: f64,      // Mutation
    pub t: f64,      // Time
    pub omega: f64,  // Angular momentum (Ω)
}

impl CRSMState {
    pub fn magnitude(&self) -> f64 {
        (self.c.powi(2) + self.r.powi(2) + self.s.powi(2) +
         self.m.powi(2) + self.omega.powi(2)).sqrt()
    }

    pub fn coherence(&self) -> f64 {
        self.c * self.r / (1.0 + self.m)
    }

    pub fn entropy(&self) -> f64 {
        -self.s * self.s.ln()
    }
}
