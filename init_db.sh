#!/bin/bash
cd /home/ubuntu/indian_equity_research_assistant
export PYTHONPATH=/home/ubuntu/indian_equity_research_assistant
python3.11 -m src.database.init_db
