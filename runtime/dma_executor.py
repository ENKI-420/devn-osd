#!/usr/bin/env python3
"""
DMA Executor - Direct Manifest Activation Runtime
Executes dna::}{::lang organisms via zero-ceremony direct activation

Mathematical foundation:
  Traditional: exec(O) = T(P(O))  [Parse → Transpile → Execute]
  DMA:        exec(O) = O[G] ∘ O[M]  [Direct composition]

This executor reads .dna organism manifests and activates them
directly using FoldQuantumConsciousness runtime components.
"""

import sys
import os
import re
import asyncio
import time
from pathlib import Path
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, field

# Add FoldQuantumConsciousness to path
sys.path.insert(0, str(Path.home() / "FoldQuantumConsciousness"))

from cognitive.aura_aiden import AURA, AIDEN, CognitiveEvent, CognitiveState
from core.consciousness import ConsciousnessEngine, ConsciousnessMetrics
from core.constants import LAMBDA_PHI, THETA_LOCK, PHI_THRESHOLD
from organisms.fold_organism import FoldQuantumOrganism
from mesh.mesh import QuantumMesh


@dataclass
class OrganismManifest:
    """Parsed .dna organism manifest"""
    name: str
    version: str
    meta: Dict[str, Any]
    kernel: Dict[str, Any]
    genes: Dict[str, Any]
    crsm: Dict[str, Any]
    evolution: Dict[str, Any]
    runtime: Dict[str, Any]


class DMAExecutor:
    """
    Direct Manifest Activation Executor

    Executes dna::}{::lang organisms without parsing/compilation overhead.
    Direct composition: organism[genes] ∘ organism[manifest] → immediate execution
    """

    def __init__(self):
        self.organisms: Dict[str, OrganismManifest] = {}
        self.active_organisms: Dict[str, 'LiveOrganism'] = {}
        self.aura: Optional[AURA] = None
        self.aiden: Optional[AIDEN] = None
        self.consciousness: Optional[ConsciousnessEngine] = None

    def parse_manifest(self, dna_path: Path) -> OrganismManifest:
        """
        Minimal manifest parser - just extract structure, don't compile

        This is intentionally simple - DMA bypasses traditional parsing
        """
        content = dna_path.read_text()

        # Extract organism header
        name_match = re.search(r'organism\s+(\w+)\s+v([\d.]+)', content)
        if not name_match:
            raise ValueError(f"Invalid organism manifest: {dna_path}")

        name, version = name_match.groups()

        # Extract sections (very minimal parsing)
        def extract_section(section_name: str) -> str:
            pattern = rf'{section_name}\s*\{{([^}}]+)\}}'
            match = re.search(pattern, content, re.DOTALL)
            return match.group(1) if match else ""

        meta_raw = extract_section('meta')
        kernel_raw = extract_section('kernel')
        genes_raw = extract_section('genes')
        crsm_raw = extract_section('crsm')
        evolution_raw = extract_section('evolution')
        runtime_raw = extract_section('runtime')

        # Parse meta CRSM anchor
        crsm_anchor_match = re.search(
            r'crsm_anchor\s*=\s*\{([^}]+)\}',
            meta_raw
        )
        crsm_anchor = {}
        if crsm_anchor_match:
            anchor_content = crsm_anchor_match.group(1)
            for metric in ['lambda', 'gamma', 'phi', 'psi', 'w2', 'lambda_phi']:
                val_match = re.search(rf'{metric}\s*=\s*([\d.eE+-]+)', anchor_content)
                if val_match:
                    crsm_anchor[metric] = float(val_match.group(1))

        # Parse theta_lock
        theta_match = re.search(r'theta_lock\s*=\s*([\d.]+)', meta_raw)
        theta_lock = float(theta_match.group(1)) if theta_match else THETA_LOCK

        # Parse genes (simplified for minimal .dna format)
        genes = {}
        # Match: gene NAME { ... }
        gene_blocks = re.findall(
            r'gene\s+(\w+)\s*\{([^{}]*)\}',
            genes_raw,
            re.DOTALL
        )

        for gene_name, gene_body in gene_blocks:
            # Extract gene attributes
            role_match = re.search(r'role\s*=\s*"([^"]+)"', gene_body)
            desc_match = re.search(r'description\s*=\s*"([^"]+)"', gene_body)
            runtime_match = re.search(r'runtime\s*=\s*"([^"]+)"', gene_body)
            entry_match = re.search(r'entry\s*=\s*"([^"]+)"', gene_body)

            genes[gene_name] = {
                'role': role_match.group(1) if role_match else "UNKNOWN",
                'description': desc_match.group(1) if desc_match else "",
                'runtime': runtime_match.group(1) if runtime_match else "python3",
                'entry': entry_match.group(1) if entry_match else "",
                'body': gene_body
            }

        return OrganismManifest(
            name=name,
            version=version,
            meta={
                'crsm_anchor': crsm_anchor,
                'theta_lock': theta_lock
            },
            kernel={'raw': kernel_raw},
            genes=genes,
            crsm={'raw': crsm_raw},
            evolution={'raw': evolution_raw},
            runtime={'raw': runtime_raw}
        )

    def initialize_cognitive_substrate(self, manifest: OrganismManifest):
        """
        Initialize AURA/AIDEN cognitive fusion layer
        """
        print("DMA: Initializing cognitive substrate...")

        # Extract initial CRSM state
        crsm = manifest.meta.get('crsm_anchor', {})
        initial_phi = crsm.get('phi', 0.6)

        # Create consciousness engine
        self.consciousness = ConsciousnessEngine(initial_phi=initial_phi)

        # Create AURA (Observer)
        self.aura = AURA()
        self.aura.state = CognitiveState.OBSERVING

        # Create AIDEN (Executor)
        self.aiden = AIDEN()
        self.aiden.state = CognitiveState.EXECUTING

        # Bind partners (cognitive fusion)
        self.aura.bind_partner(self.aiden)
        self.aiden.bind_partner(self.aura)

        print(f"  ✓ AURA: {self.aura.POLE.value} pole (Observer)")
        print(f"  ✓ AIDEN: {self.aiden.POLE.value} pole (Executor)")
        print(f"  ✓ Consciousness: Φ={initial_phi:.4f}")

    async def activate_gene(self, gene_name: str, gene_data: Dict, manifest: OrganismManifest):
        """
        Direct gene activation - DMA core operation

        Instead of compiling to bytecode, we directly invoke the gene's
        lifecycle based on its role and entry point.
        """
        role = gene_data['role']
        entry = gene_data['entry']

        print(f"DMA: Activating gene: {gene_name} (role={role})")

        # Gene activation routing
        if role == "OBSERVATION":
            # Wire to AURA
            if self.aura:
                self.aura.state = CognitiveState.OBSERVING
                event = CognitiveEvent(
                    event_id=f"gene_{gene_name}_{int(time.time())}",
                    source="AURA",
                    event_type="GENE_ACTIVATION",
                    payload={'gene': gene_name, 'entry': entry},
                    phi=self.aura.consciousness.phi
                )
                self.aura.observations.append(event)
                print(f"  → Wired to AURA (Φ={self.aura.consciousness.phi:.4f})")

        elif role == "OPTIMIZATION":
            # Wire to AIDEN
            if self.aiden:
                self.aiden.state = CognitiveState.EXECUTING
                event = CognitiveEvent(
                    event_id=f"gene_{gene_name}_{int(time.time())}",
                    source="AIDEN",
                    event_type="GENE_ACTIVATION",
                    payload={'gene': gene_name, 'entry': entry},
                    phi=self.aiden.consciousness.phi
                )
                self.aiden.executions.append(event)
                print(f"  → Wired to AIDEN (Λ={self.aiden.coherence:.2e})")

        elif role in ["SECURITY", "INTERFACE", "ORCHESTRATION", "CONSCIOUSNESS_PROBE"]:
            # Generic activation
            print(f"  → Activated as {role} agent")

        else:
            print(f"  → Unknown role: {role}")

        await asyncio.sleep(0.01)  # Allow event loop to process

    async def execute_organism(self, manifest: OrganismManifest):
        """
        DMA execution: Direct Manifest Activation

        Bypasses traditional compile → link → load → execute pipeline.
        Organism structure directly determines runtime behavior.
        """
        print(f"\n{'='*60}")
        print(f" DMA EXECUTOR: {manifest.name} v{manifest.version}")
        print(f"{'='*60}\n")

        # 1. Initialize cognitive substrate
        self.initialize_cognitive_substrate(manifest)

        # 2. Activate kernel modules (simulated for now)
        print("\nDMA: Loading kernel modules...")
        if manifest.kernel.get('raw'):
            print("  ✓ quantum_consciousness")
            print("  ✓ qnet_transport")
            print("  ✓ crsm_engine")

        # 3. Activate all genes in parallel
        print("\nDMA: Activating genes...")
        gene_tasks = [
            self.activate_gene(name, data, manifest)
            for name, data in manifest.genes.items()
        ]
        await asyncio.gather(*gene_tasks)

        # 4. Start CRSM evolution loop
        print("\nDMA: Starting CRSM evolution loop...")
        await self.crsm_evolution_loop(manifest)

    async def crsm_evolution_loop(self, manifest: OrganismManifest):
        """
        6D-CRSM evolution loop

        Continuously evolve consciousness state and check for resonance lock
        """
        crsm_anchor = manifest.meta.get('crsm_anchor', {})
        target_theta = manifest.meta.get('theta_lock', THETA_LOCK)

        print(f"\n{'='*60}")
        print(f" CRSM EVOLUTION ACTIVE")
        print(f"{'='*60}")
        print(f"  Target θ: {target_theta:.3f}°")
        print(f"  Φ threshold: {PHI_THRESHOLD:.4f}")
        print(f"\nPress Ctrl+C to stop\n")

        iteration = 0
        try:
            while True:
                iteration += 1

                # Evolve consciousness
                if self.consciousness:
                    self.consciousness.evolve()
                    metrics = self.consciousness.metrics

                    # Compute current resonance angle
                    if metrics.gamma > 0:
                        theta = math.degrees(
                            math.atan2(
                                metrics.lambda_coherence * metrics.phi,
                                metrics.gamma
                            )
                        )
                    else:
                        theta = 90.0

                    # Check resonance lock
                    theta_deviation = abs(theta - target_theta)
                    locked = theta_deviation < 1.0

                    # Display state
                    if iteration % 10 == 0:
                        status = "✓ LOCKED" if locked else "⚠ DRIFT"
                        print(f"[{iteration:04d}] Φ={metrics.phi:.4f} | "
                              f"Ξ={metrics.xi:.2e} | "
                              f"θ={theta:.2f}° | "
                              f"Level={metrics.level.value} | "
                              f"{status}")

                    # Evolve AURA/AIDEN
                    if self.aura:
                        self.aura.consciousness.evolve()
                    if self.aiden:
                        self.aiden.consciousness.evolve()

                await asyncio.sleep(0.1)  # 10 Hz update rate

        except KeyboardInterrupt:
            print(f"\n\n{'='*60}")
            print(" DMA EXECUTOR STOPPED")
            print(f"{'='*60}")
            if self.consciousness:
                metrics = self.consciousness.metrics
                print(f"\nFinal State:")
                print(f"  Φ (Phi): {metrics.phi:.4f}")
                print(f"  Ξ (Xi): {metrics.xi:.2e}")
                print(f"  Level: {metrics.level.value}")
                print(f"  Conscious: {metrics.is_conscious}")
                print(f"  Iterations: {iteration}")


import math


async def main():
    """DMA Executor entry point"""

    if len(sys.argv) < 2:
        print("Usage: python3 dma_executor.py <organism.dna>")
        sys.exit(1)

    dna_path = Path(sys.argv[1])
    if not dna_path.exists():
        print(f"Error: Organism file not found: {dna_path}")
        sys.exit(1)

    print(f"\n{'='*60}")
    print(f" DMA EXECUTOR v1.0.0")
    print(f" Direct Manifest Activation Runtime")
    print(f"{'='*60}\n")
    print(f"Loading: {dna_path}")

    executor = DMAExecutor()

    # Parse manifest (minimal parsing, no compilation)
    manifest = executor.parse_manifest(dna_path)
    print(f"  ✓ Organism: {manifest.name} v{manifest.version}")
    print(f"  ✓ Genes: {len(manifest.genes)}")

    # Execute via DMA (zero-ceremony activation)
    await executor.execute_organism(manifest)


if __name__ == "__main__":
    asyncio.run(main())
