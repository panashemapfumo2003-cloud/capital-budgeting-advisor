import math
import sys

def compute_payback_period(initial_investment, cash_flows):
    if initial_investment <= 0:
        raise ValueError("Initial investment must be positive")
    cumulative = 0.0
    for i, cf in enumerate(cash_flows, start=1):
        cumulative += cf
        if cumulative >= initial_investment:
            prev_cumulative = cumulative - cf
            fraction = (initial_investment - prev_cumulative) / cf if cf != 0 else 0
            return i - 1 + fraction
    return float('inf')


def compute_npv(initial_investment, cash_flows, discount_rate):
    npv = -initial_investment
    for t, cf in enumerate(cash_flows, start=1):
        npv += cf / ((1 + discount_rate) ** t)
    return npv


def compute_irr(initial_investment, cash_flows, guess=0.1, tol=1e-6, max_iter=200):
    def npv(rate):
        total = -initial_investment
        for t, cf in enumerate(cash_flows, start=1):
            total += cf / ((1 + rate) ** t)
        return total

    x0 = guess
    for _ in range(max_iter):
        f = npv(x0)
        df = sum(-t * cf / ((1 + x0) ** (t + 1)) for t, cf in enumerate(cash_flows, start=1))
        if abs(df) < 1e-12:
            break
        x1 = x0 - f / df
        if abs(x1 - x0) < tol:
            return x1
        x0 = x1
    lo, hi = -0.999, 10.0
    f_lo, f_hi = npv(lo), npv(hi)
    if f_lo * f_hi > 0:
        return None
    for _ in range(max_iter):
        mid = (lo + hi) / 2
        f_mid = npv(mid)
        if abs(f_mid) < tol:
            return mid
        if f_lo * f_mid < 0:
            hi, f_hi = mid, f_mid
        else:
            lo, f_lo = mid, f_mid
    return (lo + hi) / 2


def evaluate_payback(payback, cutoff_years):
    if payback == float('inf'):
        return "Reject (never recovered)"
    return "Accept" if payback <= cutoff_years else "Reject"


def evaluate_npv(npv):
    return "Accept" if npv >= 0 else "Reject"


def evaluate_irr(irr, required_rate):
    if irr is None:
        return "Reject (IRR not found)"
    return "Accept" if irr >= required_rate else "Reject"


def describe(mask, value):
    if mask == 'payback':
        if value == float('inf'):
            return "Payback period is longer than forecast horizon."
        return f"Payback period is {value:.2f} years."
    if mask == 'npv':
        return f"Net Present Value (NPV) is {value:.2f}."
    if mask == 'irr':
        return f"Internal Rate of Return (IRR) is {value * 100:.2f}%" if value is not None else "IRR could not be found."
    return ""


def parser(msg):
    normalized = msg.strip().lower()
    if "help" in normalized:
        return "help"
    if "payback" in normalized:
        return "payback"
    if "npv" in normalized:
        return "npv"
    if "irr" in normalized:
        return "irr"
    if "exit" in normalized or "quit" in normalized:
        return "exit"
    return "unknown"


def chatbot_response(message):
    cmd = parser(message)
    if cmd == 'help':
        return "I can compute payback period, NPV, and IRR. Ask e.g. 'calculate npv'. Type 'exit' to close."
    if cmd == 'payback':
        return "Use Payback from menu then input investment and cash flows."
    if cmd == 'npv':
        return "Use NPV from menu then input discount rate and cash flows."
    if cmd == 'irr':
        return "Use IRR from menu; this finds the discount rate for NPV = 0."
    if cmd == 'exit':
        return "Choose menu option 5 to exit."
    return "Tell me your target: enter a method or ask for help."


def read_float(prompt, min_value=None, max_value=None):
    while True:
        try:
            x = float(input(prompt).strip())
            if min_value is not None and x < min_value:
                print(f"Enter a number >= {min_value}")
                continue
            if max_value is not None and x > max_value:
                print(f"Enter a number <= {max_value}")
                continue
            return x
        except ValueError:
            print("Please enter a valid number.")


def read_cash_flows():
    flows = []
    print("Enter annual cash flows one per line, blank to finish:")
    while True:
        s = input(f"Year {len(flows) + 1} cash flow: ").strip()
        if s == "":
            break
        try:
            flows.append(float(s))
        except ValueError:
            print("Number expected, try again.")
    if not flows:
        print("At least one cash flow required. Try again.")
        return read_cash_flows()
    return flows


def main():
    print("Capital Budgeting AI Advisor")
    print("Methods supported: Payback Period, NPV, IRR")

    while True:
        print("\nMenu:")
        print("1) Payback period")
        print("2) NPV")
        print("3) IRR")
        print("4) Chatbot question")
        print("5) Exit")

        choice = input("Select an option (1-5): ").strip()
        if choice == '5':
            print("Exiting. Thank you!")
            break
        elif choice == '1':
            inv = read_float("Initial investment amount: ", min_value=0.0)
            flows = read_cash_flows()
            cutoff = read_float("Maximum acceptable payback (years): ", min_value=0.0)
            payback = compute_payback_period(inv, flows)
            decision = evaluate_payback(payback, cutoff)
            print(describe('payback', payback))
            print(f"Decision: {decision}")
        elif choice == '2':
            inv = read_float("Initial investment amount: ", min_value=0.0)
            flows = read_cash_flows()
            rate = read_float("Discount rate (decimal, e.g., 0.10 for 10%): ", min_value=-0.999, max_value=1e6)
            npv = compute_npv(inv, flows, rate)
            decision = evaluate_npv(npv)
            print(describe('npv', npv))
            print(f"Decision: {decision}")
        elif choice == '3':
            inv = read_float("Initial investment amount: ", min_value=0.0)
            flows = read_cash_flows()
            required = read_float("Required rate of return (decimal, e.g., 0.12): ", min_value=-0.999, max_value=1e6)
            irr = compute_irr(inv, flows)
            decision = evaluate_irr(irr, required)
            print(describe('irr', irr))
            print(f"Decision: {decision}")
        elif choice == '4':
            question = input("Ask the chatbot: ")
            print(chatbot_response(question))
        else:
            print("Invalid selection; choose 1-5.")


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\nGoodbye.")
        sys.exit(0)
