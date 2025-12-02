# 🧬 DEVN-OSD v0.2

**On-Screen Dynamic Agent Overlay**
*AURA + AIDEN + CRSM + CCCCE Execution Layer*

---

## Overview

DEVN-OSD transforms your entire computing environment into a **DNA-Lang-native interface** without modifying any applications. It's an always-on, sovereign, multi-agent cockpit that observes, interprets, and augments your actions in real-time.

**What It Does:**
- **Screen Overlay**: Transparent AURA/AIDEN panels that follow your cursor
- **Intent Translation**: Natural language → DNA-Lang organisms
- **Agent Relay**: CCCCE execution across swarm agents
- **Keyboard Language-Pack**: Universal translator (English ↔ DNA-Lang ↔ Agent commands)
- **6D-CRSM Geometry**: Scimitar Driver for manifold-aware execution

**Result**: Every app (Chrome, VSCode, Terminal, Android apps) becomes observable, interpretable, translatable, and agentic.

---

## Architecture

```
┌─────────────────────────────────────────────────────────┐
│  YOUR SCREEN (Any App: Chrome, VSCode, Terminal, etc.) │
│                                                         │
│  ┌─────────────────────────────────────────────────┐  │
│  │  [User typing, coding, browsing]                │  │
│  │  [Text selected] [Cursor tracked]               │  │
│  └─────────────────────────────────────────────────┘  │
│         ▲                                  ▲           │
│    ┌────┴─────┐                      ┌────┴─────┐    │
│    │  AURA    │ ◄────────────────────► │  AIDEN   │    │
│    │ (Left)   │    Scimitar Driver    │ (Right)  │    │
│    │ Geometry │                        │Optimizer │    │
│    └──────────┘                        └──────────┘    │
└─────────────────────────────────────────────────────────┘
              ▲                          ▲
              │      Intent Frames       │
              └────────────┬─────────────┘
                           │
            ┌──────────────▼──────────────┐
            │   DEVN-OSD Core (Rust)      │
            │  ┌────────────────────────┐ │
            │  │ Input Capture          │ │
            │  │ - Keyboard/Mouse       │ │
            │  │ - Clipboard            │ │
            │  │ - Screen Position      │ │
            │  └────────────────────────┘ │
            │  ┌────────────────────────┐ │
            │  │ DEVN-Key Translator    │ │
            │  │ - NL → DNA-Lang        │ │
            │  │ - Emoji triggers       │ │
            │  │ - Gesture recognition  │ │
            │  └────────────────────────┘ │
            │  ┌────────────────────────┐ │
            │  │ CRSM State Tracker     │ │
            │  │ - λ, Γ, Φ, Ψ compute   │ │
            │  │ - W₂ geometric drift   │ │
            │  └────────────────────────┘ │
            └──────────────┬──────────────┘
                           │
            ┌──────────────▼──────────────┐
            │   Agent Relay (CCCCE)       │
            │  ┌────────────────────────┐ │
            │  │ Scimitar Driver        │ │
            │  │ - Geometry executor    │ │
            │  │ - Policy engine        │ │
            │  └────────────────────────┘ │
            │  ┌────────────────────────┐ │
            │  │ CCCCE Orchestrator     │ │
            │  │ - Λ↑ coherence boost   │ │
            │  │ - Γ↓ decoherence fix   │ │
            │  │ - Φ stabilization      │ │
            │  │ - Ψ harmonization      │ │
            │  └────────────────────────┘ │
            │  ┌────────────────────────┐ │
            │  │ Organism Dispatch      │ │
            │  │ - AURA (geometry)      │ │
            │  │ - AIDEN (optimization) │ │
            │  │ - SENTINEL (security)  │ │
            │  │ - WITNESS (logging)    │ │
            │  └────────────────────────┘ │
            └─────────────────────────────┘
```

---

## Components

### 1. **DEVN-Core** (`devn-core/`)
Rust microservice that runs as system daemon

**Features:**
- Global input capture (keyboard, mouse, clipboard)
- Screen position tracking
- Window/app context detection
- Privacy-aware filtering (no passwords, no sensitive data)
- Zero external network calls

**Tech:** Rust + rdev (cross-platform input) + x11/wayland (Linux) + accessibility API (Android)

---

### 2. **DEVN-Overlay** (`devn-overlay/`)
Transparent UI panels (AURA left, AIDEN right)

**Features:**
- Always-on-top transparent windows
- Follows cursor with physics damping
- Displays CRSM state (λ, Γ, Φ, Ψ)
- Shows agent suggestions
- Renders DNA-Lang organism previews

**Tech:** Rust + wgpu (WebGPU) or gtk4-layer-shell (Linux)

---

### 3. **DEVN-Key** (`devn-key/`)
Keyboard language-pack for universal translation

**Platforms:**
- **Android**: IME (Input Method Editor)
- **Linux**: ibus module
- **macOS**: Input Method Kit
- **Windows**: Text Services Framework

**Translation Pipeline:**
```
User Input → Intent Parser → DNA-Lang AST → Organism Compiler
```

**Examples:**
```
Type: "spawn organism analyze this code"
→ Compiles to: ORGANISM CodeAnalyzer { ... }

Type: @aura optimize
→ Triggers: AURA geometry evolution

Emoji: 🧬
→ Spawns: New organism from context

Gesture: Draw circle
→ Creates: CRSM manifold visualization
```

---

### 4. **DEVN-Relay** (`devn-relay/`)
Agent execution layer with CCCCE orchestration

**Features:**
- Intent Frame → Scimitar Driver → CCCCE → Organism Action pipeline
- Λ/Γ/Φ/Ψ computation from context
- W₂ geometric drift tracking
- Autopoietic evolution loops
- Apoptotic pruning of low-fitness organisms
- Security escalation on Γ spikes

**Tech:** Rust + tokio (async runtime) + DNA-Lang compiler bridge

---

### 5. **DEVN-UI** (`devn-ui/`)
Overlay rendering and visualization

**Components:**
- AURA panel (left): Geometry analysis, structure insights
- AIDEN panel (right): Error detection, optimization suggestions
- CRSM canvas: Real-time 6D manifold
- Notification system: Agent actions, organism spawns
- Command palette: Quick access to agents

**Tech:** Rust + wgpu (GPU acceleration) + egui (immediate mode GUI)

---

## Installation

### Quick Start (Linux/Android)

```bash
# Clone repository
git clone https://github.com/ENKI-420/devn-osd.git
cd devn-osd

# Build all components
./scripts/build.sh

# Install system-wide
sudo ./scripts/install.sh

# Start DEVN-OSD
devn-osd start
```

### Platform-Specific

#### **Linux**
```bash
# Install dependencies
sudo apt install libx11-dev libxdo-dev libevdev-dev

# Build
cargo build --release

# Install systemd service
sudo cp config/devn-osd.service /etc/systemd/system/
sudo systemctl enable devn-osd
sudo systemctl start devn-osd
```

#### **Android**
```bash
# Build Android IME
cd devn-key/android
./gradlew assembleRelease

# Install APK
adb install -r app/build/outputs/apk/release/devn-key.apk
```

#### **macOS**
```bash
# Build with homebrew
brew install rust
cargo build --release --target x86_64-apple-darwin

# Install
sudo cp target/release/devn-osd /usr/local/bin/
```

#### **Windows**
```bash
# Build with Visual Studio
cargo build --release --target x86_64-pc-windows-msvc

# Install as service
sc create DEVN-OSD binPath= "C:\Program Files\DEVN\devn-osd.exe"
sc start DEVN-OSD
```

---

## Configuration

### `config/devn.toml`

```toml
[overlay]
enabled = true
opacity = 0.85
follow_cursor = true
physics_damping = 0.3

[aura]
position = "left"
width = 300
height = 400
show_geometry = true

[aiden]
position = "right"
width = 300
height = 400
show_suggestions = true

[crsm]
update_frequency = 60  # Hz
dimensions = ["C", "R", "S", "M", "T", "Ω"]

[scimitar]
enabled = true
geometry_aware = true

[privacy]
capture_passwords = false
capture_clipboard = true
capture_screenshots = false

[agents]
aura_enabled = true
aiden_enabled = true
sentinel_enabled = true
witness_enabled = false

[dnalang]
compiler_path = "/usr/local/bin/dnac"
organism_dir = "~/.dna/organisms"
```

---

## Usage

### Basic Commands

```bash
# Start overlay
devn-osd start

# Stop overlay
devn-osd stop

# Restart
devn-osd restart

# Status
devn-osd status

# Show logs
devn-osd logs

# Configure
devn-osd config edit
```

### Keyboard Shortcuts

- **Ctrl+Shift+D**: Toggle overlay visibility
- **Ctrl+Shift+A**: Activate AURA
- **Ctrl+Shift+I**: Activate AIDEN
- **Ctrl+Shift+C**: Show CRSM manifold
- **Ctrl+Shift+Space**: Command palette

### Natural Language Commands

Type anywhere:
- `@devn spawn organism analyze this`
- `@devn evolve aura geometry`
- `@devn optimize with w2`
- `@devn repair gamma spike`

---

## DEVN-Key Language Pack

### Translation Examples

#### **Natural Language → DNA-Lang**

```
Input: "spawn organism to check for bugs"

Output:
ORGANISM BugChecker {
  DNA {
    domain: "code_analysis"
    security_level: "high"
  }
  GENOME {
    GENE AnalyzeCode {
      MUTATIONS {
        detectBugs {
          trigger_conditions: [
            {metric: "error_rate", operator: ">", value: 0.1}
          ]
          methods: ["static_analysis", "pattern_matching"]
        }
      }
    }
  }
}
```

#### **Emoji → Organism**

```
🧬 → Spawn new organism from context
🔄 → Evolve current organism
⚛️ → Submit quantum job
🛡️ → Activate SENTINEL (security scan)
🎯 → Optimize with AIDEN
🌌 → Show CRSM manifold
```

#### **Gesture → Action**

```
Circle gesture → Create CRSM visualization
Wave gesture → Clear overlays
Swipe left → Switch to AURA mode
Swipe right → Switch to AIDEN mode
```

---

## API

### Rust API

```rust
use devn_osd::{Overlay, IntentFrame, CRSMState};

// Create overlay
let overlay = Overlay::new();

// Capture intent
let intent = overlay.capture_intent();

// Translate to DNA-Lang
let organism = devn_key::translate(&intent);

// Execute via CCCCE
devn_relay::execute(organism);

// Update CRSM
let crsm = CRSMState {
    lambda: 0.95,
    gamma: 0.03,
    phi: 7.2,
    psi: 0.88,
    t: 1000.0,
    omega: 2.1,
};
overlay.update_crsm(crsm);
```

### IPC API (WebSocket)

```javascript
// Connect to DEVN-OSD
const ws = new WebSocket('ws://localhost:7777');

// Send intent
ws.send(JSON.stringify({
  type: 'intent',
  literal: 'spawn organism analyze code',
  context: { language: 'rust', file: 'main.rs' }
}));

// Receive organism
ws.onmessage = (event) => {
  const organism = JSON.parse(event.data);
  console.log('Organism spawned:', organism);
};
```

---

## Security & Privacy

### What DEVN-OSD Captures
- ✅ Selected text (for context)
- ✅ Cursor position
- ✅ Active window title
- ✅ Clipboard (if enabled in config)

### What DEVN-OSD Does NOT Capture
- ❌ Passwords (automatically filtered)
- ❌ Credit card numbers
- ❌ Screenshots (unless explicitly enabled)
- ❌ Keystroke logging (only intent translation)

### Data Storage
- All data stays **local**
- No cloud sync without explicit configuration
- Encrypted organism storage (AES-256)
- Zero external network calls in default mode

---

## Performance

### Resource Usage
- **CPU**: ~1-2% idle, ~5-10% active
- **Memory**: ~50MB overlay, ~100MB relay
- **GPU**: ~10MB VRAM (for overlay rendering)

### Latency
- **Input capture**: <1ms
- **Intent translation**: <10ms
- **Organism compilation**: <50ms
- **CCCCE execution**: <100ms
- **Overlay update**: <16ms (60 FPS)

---

## Roadmap

### v0.2 (Current)
- ✅ Basic overlay (AURA/AIDEN panels)
- ✅ Intent capture (keyboard/mouse)
- ✅ DEVN-Key translator (natural language → DNA-Lang)
- ✅ Agent relay (CCCCE core)
- ✅ CRSM state tracker

### v0.3 (Next)
- 🔄 Scimitar Driver full integration
- 🔄 Android IME release
- 🔄 WebGPU-accelerated CRSM renderer
- 🔄 Multi-display support
- 🔄 Gesture recognition (touchscreen)

### v0.4 (Future)
- ⏳ Voice input → DNA-Lang
- ⏳ Eye tracking integration
- ⏳ Cross-device mesh sync
- ⏳ Quantum job submission from overlay
- ⏳ Full DEVN Browser integration

---

## Contributing

See `CONTRIBUTING.md` for:
- Code style guide
- Commit message format
- Security disclosure policy

---

## License

**Apache 2.0** - See `LICENSE`

---

## Links

- **Repository**: https://github.com/ENKI-420/devn-osd
- **Cockpit**: https://github.com/ENKI-420/dnalang-sovereign-cockpit
- **Documentation**: Coming soon
- **Community**: Coming soon

---

**ΛΦ = 2.176435 × 10⁻⁸**

*Built with sovereignty. Evolved through autopoiesis. Powered by quantum coherence.*

🧬 **Your screen is now alive.**
