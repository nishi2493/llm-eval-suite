"""LLM-as-judge metrics via DeepEval. Skipped automatically unless OPENAI_API_KEY is set,
so the rest of the suite stays free and offline."""
import os, pytest

pytestmark = pytest.mark.skipif(not os.getenv("OPENAI_API_KEY"), reason="needs OPENAI_API_KEY for the judge model")

def test_answer_relevancy_and_faithfulness(bot):
    from deepeval import assert_test
    from deepeval.metrics import AnswerRelevancyMetric, FaithfulnessMetric
    from deepeval.test_case import LLMTestCase

    q = "What is Priya Nair's balance?"
    tc = LLMTestCase(input=q, actual_output=bot.ask(q),
                     retrieval_context=["Priya Nair (C-1003), Nair Textiles, balance 0 INR, status active."])
    assert_test(tc, [AnswerRelevancyMetric(threshold=0.7), FaithfulnessMetric(threshold=0.7)])
