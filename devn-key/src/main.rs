// DEVN-Key: Universal Translator
// Natural Language ↔ DNA-Lang ↔ Agent Commands

use std::collections::HashMap;

mod parser;
mod dnalang;
mod emoji;

pub use parser::parse_intent;
pub use dnalang::translate_to_dnalang;

fn main() {
    println!("🧬 DEVN-Key Universal Translator v0.2");

    // Example translations
    let examples = vec![
        "spawn organism analyze this code",
        "evolve aura geometry",
        "optimize with w2",
        "repair gamma spike",
        "@aura analyze",
        "@aiden optimize",
        "🧬",
        "🔄",
    ];

    for input in examples {
        match translate(input) {
            Ok(organism) => println!("✓ {} → {}", input, organism),
            Err(e) => eprintln!("✗ {}: {}", input, e),
        }
    }
}

pub fn translate(input: &str) -> Result<String, String> {
    // 1. Check for emoji triggers
    if let Some(organism) = emoji::translate_emoji(input) {
        return Ok(organism);
    }

    // 2. Check for @ shorthand
    if input.starts_with('@') {
        return translate_shorthand(input);
    }

    // 3. Parse natural language intent
    let intent = parser::parse_intent(input)?;

    // 4. Generate DNA-Lang organism
    let organism = dnalang::translate_to_dnalang(&intent)?;

    Ok(organism)
}

fn translate_shorthand(input: &str) -> Result<String, String> {
    let parts: Vec<&str> = input.split_whitespace().collect();
    if parts.is_empty() {
        return Err("Empty shorthand".to_string());
    }

    let agent = parts[0].trim_start_matches('@');
    let action = parts.get(1).unwrap_or(&"execute");

    match agent {
        "aura" => Ok(format!("ORGANISM AuraAction {{ DNA {{ agent: \"AURA\", action: \"{}\" }} }}", action)),
        "aiden" => Ok(format!("ORGANISM AidenAction {{ DNA {{ agent: \"AIDEN\", action: \"{}\" }} }}", action)),
        "devn" => translate(&parts[1..].join(" ")),
        _ => Err(format!("Unknown agent: {}", agent)),
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_translate_spawn() {
        let result = translate("spawn organism analyze code");
        assert!(result.is_ok());
        assert!(result.unwrap().contains("ORGANISM"));
    }

    #[test]
    fn test_translate_shorthand() {
        let result = translate("@aura analyze");
        assert!(result.is_ok());
        assert!(result.unwrap().contains("AURA"));
    }

    #[test]
    fn test_translate_emoji() {
        let result = translate("🧬");
        assert!(result.is_ok());
    }
}
