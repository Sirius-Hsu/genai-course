import gradio as Gradio
import torch as Torch


Instruction = (
    "Use the supplied financial evidence to answer the question. "
    "Return exactly two lines: Answer: <answer>; "
    "Calculation: <FinQA calculation program>. Keep the wording concise and factual."
)


def FormatPrompt(Input):
    return (
        f"### Instruction:\n{Instruction}\n\n"
        f"### Input:\n{Input}\n\n### Response:\n"
    )


@Torch.inference_mode()
def Generate(Model, Tokenizer, Prompt):
    Tokens = Tokenizer(Prompt, return_tensors="pt", add_special_tokens=True)
    Tokens = Tokens.to(Model.get_input_embeddings().weight.device)
    Output = Model.generate(
        **Tokens,
        max_new_tokens=128,
        do_sample=False,
        use_cache=True,
        pad_token_id=Tokenizer.eos_token_id,
        eos_token_id=Tokenizer.eos_token_id,
    )
    return Tokenizer.decode(
        Output[0, Tokens["input_ids"].shape[1]:], skip_special_tokens=True
    ).strip()


def Compare(Model, Tokenizer, Input):
    Prompt = FormatPrompt(Input)
    with Model.disable_adapter():
        Base = Generate(Model, Tokenizer, Prompt)
    Tuned = Generate(Model, Tokenizer, Prompt)
    return Base, Tuned


def BuildDemo(Model, Tokenizer, Example):
    Model.eval()

    def Respond(Input):
        return Compare(Model, Tokenizer, Input)

    with Gradio.Blocks(title="Financial Evidence Q&A") as Demo:
        Gradio.Markdown(
            "# Financial Evidence Q&A\n"
            "Provide a short financial excerpt and a question. The FinQA adapter "
            "is trained to return an answer and a calculation program. "
            "Compare its response with the base model below.\n\n"
            "Built with Meta Llama 3."
        )
        Input = Gradio.Textbox(
            label="Financial evidence and question", value=Example, lines=8
        )
        Submit = Gradio.Button("Compare responses")
        with Gradio.Row():
            Base = Gradio.Textbox(label="Base model", lines=8, interactive=False)
            Tuned = Gradio.Textbox(label="FinQA adapter", lines=8, interactive=False)
        Submit.click(
            Respond,
            inputs=Input,
            outputs=[Base, Tuned],
            concurrency_limit=1,
        )
    return Demo.queue()


if __name__ == "__main__":
    from google.colab import userdata as Userdata
    from peft import PeftModel
    from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig

    HfToken = Userdata.get("HF_TOKEN")
    BaseId = "meta-llama/Meta-Llama-3-8B"
    AdapterId = "SiriusHsu/Llama-3-8B-FinQA-QLoRA"
    Quant = BitsAndBytesConfig(
        load_in_4bit=True,
        bnb_4bit_compute_dtype=Torch.float16,
        bnb_4bit_use_double_quant=True,
        bnb_4bit_quant_type="nf4",
    )
    Tokenizer = AutoTokenizer.from_pretrained(BaseId, token=HfToken)
    Tokenizer.pad_token = Tokenizer.eos_token
    Model = AutoModelForCausalLM.from_pretrained(
        BaseId,
        token=HfToken,
        quantization_config=Quant,
        dtype=Torch.float16,
        device_map={"": 0},
        attn_implementation="sdpa",
    )
    Model = PeftModel.from_pretrained(Model, AdapterId, token=HfToken)
    Example = (
        "Evidence:\nIllustrative revenue figures: 2023: $100 million; "
        "2024: $120 million.\n\n"
        "Question: What was the percentage increase in revenue from 2023 to 2024?"
    )
    Demo = BuildDemo(Model, Tokenizer, Example)
    Demo.launch(share=True)
