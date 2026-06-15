"""Run the whole pipeline end-to-end (all four members + integration).

    python run_all.py

Each member step caches its raw downloads, so re-runs are fast and the final
dashboard + RAG work offline on a laptop (no GPU). The RAG *answer* step still
needs OPENROUTER_API_KEY in .env; retrieval works without it.
"""
from src.member1_global_stats import run as m1
from src.member2_burden_bd import run as m2
from src.member3_riskfactors import run as m3
from src.member4_text_rag import run as m4
from src.member1_global_stats import integrate


def main() -> None:
    m1.main()                 # WHO + World Bank -> global_health_stats.csv
    m2.main()                 # scraping -> hpv_policy.csv + bd_news.csv
    m3.main()                 # UCI + trials -> risk_factors.csv (+ evidence)
    m4.main()                 # Europe PMC + WHO -> text_corpus + RAG index
    integrate.main()          # merge -> master_country_year.csv + quality report
    print("\nDone. Next:")
    print("  streamlit run app/dashboard.py")
    print('  python -m app.rag.ask "How effective is HPV self-sampling?"')


if __name__ == "__main__":
    main()
