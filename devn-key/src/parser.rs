use std::collections::HashMap;

#[derive(Debug, Clone)]
pub struct Intent {
    pub action: String,      // spawn, evolve, optimize, repair
    pub target: String,      // organism, aura, gamma
    pub parameters: HashMap<String, String>,
}

pub fn parse_intent(input: &str) -> Result<Intent, String> {
    let words: Vec<&str> = input.split_whitespace().collect();

    if words.is_empty() {
        return Err("Empty input".to_string());
    }

    // Extract action (first word)
    let action = words[0].to_lowercase();

    // Extract target (second word)
    let target = words.get(1).unwrap_or(&"organism").to_string();

    // Extract parameters (remaining words)
    let parameters = extract_parameters(&words[2..]);

    Ok(Intent {
        action,
        target,
        parameters,
    })
}

fn extract_parameters(words: &[&str]) -> HashMap<String, String> {
    let mut params = HashMap::new();

    // Simple key-value extraction
    let mut i = 0;
    while i < words.len() {
        if words[i] == "with" && i + 1 < words.len() {
            params.insert("method".to_string(), words[i + 1].to_string());
            i += 2;
        } else {
            params.insert(format!("arg{}", i), words[i].to_string());
            i += 1;
        }
    }

    params
}
