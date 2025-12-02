pub fn translate_emoji(input: &str) -> Option<String> {
    match input.trim() {
        "🧬" => Some("ORGANISM SpawnFromContext { DNA { trigger: \"emoji\" } }".to_string()),
        "🔄" => Some("ORGANISM EvolveCurrentOrganism { DNA { action: \"evolve\" } }".to_string()),
        "⚛️" => Some("ORGANISM SubmitQuantumJob { DNA { backend: \"ibm_brisbane\" } }".to_string()),
        "🛡️" => Some("ORGANISM ActivateSentinel { DNA { agent: \"SENTINEL\" } }".to_string()),
        "🎯" => Some("ORGANISM OptimizeWithAIDEN { DNA { agent: \"AIDEN\" } }".to_string()),
        "🌌" => Some("ORGANISM ShowCRSM { DNA { display: \"manifold\" } }".to_string()),
        _ => None,
    }
}
