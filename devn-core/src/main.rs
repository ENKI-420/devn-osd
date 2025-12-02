// DEVN-Core: Input capture and overlay daemon
// Runs as system service, captures keyboard/mouse/clipboard

use anyhow::Result;
use rdev::{listen, Event, EventType, Key};
use std::sync::{Arc, Mutex};
use tokio::sync::mpsc;
use tracing::{info, warn, error};

mod capture;
mod intent;
mod crsm;
mod privacy;

use capture::InputCapture;
use intent::{IntentFrame, IntentMode};
use crsm::CRSMState;
use privacy::PrivacyFilter;

#[tokio::main]
async fn main() -> Result<()> {
    // Initialize tracing
    tracing_subscriber::fmt::init();

    info!("🧬 DEVN-OSD Core v0.2 starting...");

    // Create shared state
    let state = Arc::new(Mutex::new(SystemState::new()));

    // Create channels
    let (intent_tx, mut intent_rx) = mpsc::channel::<IntentFrame>(100);
    let (crsm_tx, mut crsm_rx) = mpsc::channel::<CRSMState>(100);

    // Spawn input capture thread
    let state_clone = state.clone();
    let intent_tx_clone = intent_tx.clone();
    std::thread::spawn(move || {
        capture_input_loop(state_clone, intent_tx_clone);
    });

    // Spawn CRSM computation thread
    let state_clone = state.clone();
    tokio::spawn(async move {
        crsm_computation_loop(state_clone, crsm_tx).await;
    });

    // Spawn IPC server (WebSocket)
    tokio::spawn(async move {
        start_ipc_server().await;
    });

    // Main intent processing loop
    loop {
        tokio::select! {
            Some(intent) = intent_rx.recv() => {
                process_intent(intent).await?;
            }
            Some(crsm) = crsm_rx.recv() => {
                update_crsm(crsm).await?;
            }
        }
    }
}

struct SystemState {
    cursor_pos: (f64, f64),
    active_window: String,
    clipboard: String,
    selected_text: String,
    mode: IntentMode,
    privacy_filter: PrivacyFilter,
}

impl SystemState {
    fn new() -> Self {
        Self {
            cursor_pos: (0.0, 0.0),
            active_window: String::new(),
            clipboard: String::new(),
            selected_text: String::new(),
            mode: IntentMode::Idle,
            privacy_filter: PrivacyFilter::new(),
        }
    }
}

fn capture_input_loop(
    state: Arc<Mutex<SystemState>>,
    intent_tx: mpsc::Sender<IntentFrame>,
) {
    info!("Starting input capture loop...");

    // Listen to global keyboard and mouse events
    if let Err(e) = listen(move |event: Event| {
        handle_input_event(&state, &intent_tx, event);
    }) {
        error!("Failed to listen to input events: {}", e);
    }
}

fn handle_input_event(
    state: &Arc<Mutex<SystemState>>,
    intent_tx: &mpsc::Sender<IntentFrame>,
    event: Event,
) {
    let mut state = state.lock().unwrap();

    match event.event_type {
        EventType::KeyPress(key) => {
            // Capture keystroke (with privacy filtering)
            if !state.privacy_filter.should_capture(&key) {
                return;
            }

            // Build intent frame
            let intent = build_intent_frame(&state, key);

            // Send to processing queue
            if let Err(e) = intent_tx.try_send(intent) {
                warn!("Failed to send intent: {}", e);
            }
        }
        EventType::MouseMove { x, y } => {
            state.cursor_pos = (x, y);
        }
        EventType::ButtonPress(_) => {
            // Capture selected text on click
            if let Ok(selected) = capture_selected_text() {
                state.selected_text = selected;
            }
        }
        _ => {}
    }
}

fn build_intent_frame(state: &SystemState, key: Key) -> IntentFrame {
    // Compute CRSM metrics from context
    let lambda = compute_lambda(&state);
    let gamma = compute_gamma(&state);
    let phi = compute_phi(&state);
    let psi = compute_psi(&state);

    IntentFrame {
        lambda,
        gamma,
        phi,
        psi,
        w2_delta: 0.0, // Computed by Scimitar
        literal: format!("{:?}", key),
        context: state.active_window.clone(),
        mode: state.mode,
        cursor_pos: state.cursor_pos,
        timestamp: std::time::SystemTime::now(),
    }
}

fn compute_lambda(state: &SystemState) -> f64 {
    // Coherence metric based on context stability
    // Higher λ = more coherent state
    if state.selected_text.len() > 10 {
        0.95
    } else {
        0.7
    }
}

fn compute_gamma(state: &SystemState) -> f64 {
    // Decoherence metric based on context noise
    // Lower Γ = less noisy state
    if state.active_window.contains("Terminal") {
        0.05
    } else {
        0.15
    }
}

fn compute_phi(state: &SystemState) -> f64 {
    // Integrated information capacity
    // Based on context complexity
    state.selected_text.len() as f64 / 100.0
}

fn compute_psi(state: &SystemState) -> f64 {
    // Consciousness state (organism awareness)
    // Based on user engagement
    0.88
}

fn capture_selected_text() -> Result<String> {
    // Use clipboard to capture selected text
    // In production, use accessibility API
    let mut ctx = arboard::Clipboard::new()?;
    Ok(ctx.get_text().unwrap_or_default())
}

async fn process_intent(intent: IntentFrame) -> Result<()> {
    info!("Processing intent: λ={:.3}, Γ={:.3}, Φ={:.3}, Ψ={:.3}",
        intent.lambda, intent.gamma, intent.phi, intent.psi);

    // Send to DEVN-Key for translation
    // Send to Agent Relay for execution
    // Update overlay UI

    Ok(())
}

async fn update_crsm(crsm: CRSMState) -> Result<()> {
    info!("CRSM state updated: C={:.2}, R={:.2}, S={:.2}",
        crsm.c, crsm.r, crsm.s);

    // Broadcast to overlay
    Ok(())
}

async fn crsm_computation_loop(
    state: Arc<Mutex<SystemState>>,
    crsm_tx: mpsc::Sender<CRSMState>,
) {
    let mut interval = tokio::time::interval(std::time::Duration::from_millis(16)); // 60 Hz

    loop {
        interval.tick().await;

        let state = state.lock().unwrap();

        // Compute 6D CRSM state
        let crsm = CRSMState {
            c: state.clipboard.len() as f64 / 1000.0,  // Coherence
            r: 0.85,  // Resonance
            s: compute_stability(&state),
            m: 0.12,  // Mutation potential
            t: std::time::SystemTime::now()
                .duration_since(std::time::UNIX_EPOCH)
                .unwrap()
                .as_secs_f64(),
            omega: 2.1,  // Angular momentum
        };

        if let Err(e) = crsm_tx.try_send(crsm) {
            warn!("Failed to send CRSM state: {}", e);
        }
    }
}

fn compute_stability(state: &SystemState) -> f64 {
    // Stability based on activity level
    if state.cursor_pos.0 > 0.0 && state.cursor_pos.1 > 0.0 {
        0.9
    } else {
        0.5
    }
}

async fn start_ipc_server() {
    info!("Starting IPC server on ws://localhost:7777");
    // WebSocket server for external communication
    // Allows DEVN Cockpit, DEVN Browser, etc. to connect
}
