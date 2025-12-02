use crate::parser::Intent;

pub fn translate_to_dnalang(intent: &Intent) -> Result<String, String> {
    match intent.action.as_str() {
        "spawn" => generate_spawn_organism(intent),
        "evolve" => generate_evolve_organism(intent),
        "optimize" => generate_optimize_organism(intent),
        "repair" => generate_repair_organism(intent),
        _ => Err(format!("Unknown action: {}", intent.action)),
    }
}

fn generate_spawn_organism(intent: &Intent) -> Result<String, String> {
    let target = &intent.target;
    let action = intent.parameters.get("arg0").unwrap_or(&"execute".to_string());

    Ok(format!(r#"ORGANISM {} {{
  DNA {{
    domain: "dynamic_spawn"
    security_level: "high"
    action: "{}"
  }}
  GENOME {{
    GENE ExecuteAction {{
      MUTATIONS {{
        run {{
          trigger_conditions: [
            {{metric: "lambda", operator: ">", value: 0.8}}
          ]
          methods: ["{}"]
        }}
      }}
    }}
  }}
}}"#,
        capitalize(target),
        action,
        action
    ))
}

fn generate_evolve_organism(intent: &Intent) -> Result<String, String> {
    let target = &intent.target;

    Ok(format!(r#"ORGANISM Evolve{} {{
  DNA {{
    domain: "evolution"
    target: "{}"
  }}
  GENOME {{
    GENE Evolve {{
      MUTATIONS {{
        genetic_operator: "crossover"
        fitness_function: "lambda_coherence"
      }}
    }}
  }}
}}"#,
        capitalize(target),
        target
    ))
}

fn generate_optimize_organism(intent: &Intent) -> Result<String, String> {
    let method = intent.parameters.get("method").unwrap_or(&"w2".to_string());

    Ok(format!(r#"ORGANISM Optimizer {{
  DNA {{
    domain: "optimization"
    method: "{}"
    agent: "AIDEN"
  }}
  GENOME {{
    GENE Optimize {{
      MUTATIONS {{
        algorithm: "{}"
        objective: "minimize_gamma"
      }}
    }}
  }}
}}"#,
        method,
        method
    ))
}

fn generate_repair_organism(intent: &Intent) -> Result<String, String> {
    let target = &intent.target;

    Ok(format!(r#"ORGANISM Repair{} {{
  DNA {{
    domain: "correction"
    target: "{}"
    agent: "CCCCE"
  }}
  GENOME {{
    GENE Correct {{
      MUTATIONS {{
        method: "phase_conjugate"
        target_metric: "{}"
      }}
    }}
  }}
}}"#,
        capitalize(target),
        target,
        target
    ))
}

fn capitalize(s: &str) -> String {
    let mut c = s.chars();
    match c.next() {
        None => String::new(),
        Some(f) => f.to_uppercase().collect::<String>() + c.as_str(),
    }
}
