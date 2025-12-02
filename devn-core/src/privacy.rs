use rdev::Key;

pub struct PrivacyFilter {
    password_mode: bool,
}

impl PrivacyFilter {
    pub fn new() -> Self {
        Self {
            password_mode: false,
        }
    }

    pub fn should_capture(&self, key: &Key) -> bool {
        // Don't capture in password fields
        if self.password_mode {
            return false;
        }

        // Don't capture sensitive keys
        match key {
            Key::ControlLeft | Key::ControlRight |
            Key::AltLeft | Key::AltRight |
            Key::MetaLeft | Key::MetaRight => false,
            _ => true,
        }
    }

    pub fn detect_password_field(&mut self, window_title: &str) {
        // Detect password field from window title
        self.password_mode = window_title.to_lowercase().contains("password") ||
                            window_title.to_lowercase().contains("login");
    }
}
