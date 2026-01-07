# Nodal Data & AI Challenge

Welcome to the Nodal take-home challenge! 

This project simulates a real-world data engineering scenario where you'll work with container terminal operations data. 


## Challenge Overview

You've been hired to help a container terminal optimize their operations. They've provided historical data on vessel visits and container movements. Your task is to build a data pipeline and use AI to extract insights that will help improve their operations.

**Time Expectation**: 4-8 hours. We value your time - focus on demonstrating your thinking and approach rather than building a production system.

<img src="https://png.pngtree.com/thumb_back/fh260/png-vector/20200530/ourmid/pngtree-panorama-of-the-port-terminal-png-image_2214449.jpg" alt="Nodal Data & AI Challenge Overview" />

## Your Deliverables

1. **Working System** (Dockerized)
   - Data pipeline that processes the provided JSONL files
   - AI agent or analysis tool that can query and understand the data
   - Must be runnable via simple make commands

2. **Presentation** (10-15 minutes)
   - Present as if we're the client (the terminal operators)
   - Walk through your pipeline logic and design decisions
   - Demonstrate how your AI agent works
   - Share 2-3 meaningful insights you discovered in the data
   - Discuss what you'd do differently with more time

## The Data

**Container Moves** (`data/container_moves.jsonl`)
- Container movements (loads/discharges)
- Timestamps, locations, weights, cargo types, statuses

**Vessel Visits** (`data/vessel_visits.jsonl`)
- Vessel arrivals and departures
- Port assignments, vessel characteristics, container counts

## Getting Started (Optional)

We've provided a minimal starter setup to help you get running quickly, but **you're not required to use it**. Feel free to bring your own tools, frameworks, and approaches!

### Starter Setup

The provided code demonstrates a basic MVP:
- Loads JSONL data into PostgreSQL using pandas
- Simple SQL agent that can query the database
- All containerized with Docker

```bash
# Start the environment
make up

# Load the data
make load-data

# Run the AI agent
make agent
```

### Requirements

If using the starter code:
- Docker & Docker Compose
- OpenAI API key (or swap for Anthropic/other LLM)
- Copy `.env.example` to `.env` and add your API key

## What We're Looking For

- **Problem-solving**: How do you approach understanding and structuring data?
- **Communication**: Can you explain technical concepts clearly to non-technical stakeholders?
- **AI/ML thinking**: How do you leverage AI tools effectively?
- **Practical insights**: Can you find actionable patterns in the data?
- **Engineering judgment**: What trade-offs did you make and why?

## Ideas to Explore (Optional)

- Identify operational bottlenecks or inefficiencies
- Predict vessel turnaround times
- Detect anomalies in container movements
- Build visualizations or dashboards
- Create more sophisticated AI agents
- Add data quality checks
- Implement real-time monitoring

**Remember**: You don't need to do everything. Show us your thought process and what you'd prioritize.

## Questions?

Reach out if you have any questions about the challenge or need clarification on the data or just want to bounce some ideas.

Good luck! 🚢
