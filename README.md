# OPD Token Allocation Engine

## Overview
This project implements a backend service for hospital OPD token allocation.
It supports multiple booking sources, priority handling, emergency insertions,
cancellations, and dynamic reallocation.

## Token Priority Order
1. Emergency
2. Paid Priority
3. Follow-up
4. Online Booking
5. Walk-in

## Features
- Hard slot capacity enforcement
- Dynamic token reordering
- Emergency preemption
- Waitlist handling
- Cancellation & reallocation

## API Endpoints

### Create Token
POST /token  
Params: patient_id, source

### Cancel Token
POST /token/{token_id}/cancel

### Emergency Token
POST /token/emergency

### Slot Status
GET /slot/status

## Simulation
simulation.py demonstrates:
- Normal booking
- Emergency insertion
- Cancellation handling

## How to Run
```bash
pip install -r requirements.txt
uvicorn main:app --reload
