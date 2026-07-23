# Whole-Graph Anomaly Discovery Report

## Executive Summary

Graph-based analysis across all 58 project recipients, reserve vaults, liquidity providers, operational routers, early buyers, and exchange boundaries reveals:

1. **Key Graph Anomalies**:
   - **ANO-01**: `4QaVAt...` was an omitted on-curve operational keypair controlling 25% of supply and serving as sole Squads Config Authority.
   - **ANO-02**: `CNw...` served as a unified operational router funding both official liquidity (`7WFJ...`) and coordinated buyer funding (`94Hs...`).
   - **ANO-03**: The May 27 913.36M movement was an token account transfer, leaving the protocol-level mint supply unchanged at 85,258,990.462811 SANAET.

2. **Beneficial Ownership vs Operational Routing**:
   - Shared operational routing (`CNw...`) establishes unified execution infrastructure; it does not by itself prove wash trading or common beneficial ownership.
