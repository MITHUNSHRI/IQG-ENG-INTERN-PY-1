from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.ticker import FormatStrFormatter

data = {
    'cash': 942.498,
    'todayCash': 9053.299,
    'Rev00016': 348.8300000005,
    'Rev00013': 31.99993,
    'Rev00015': 92.36,
    'Rev00017': 287.34,
    'Rev00020': 296.1,
    'Rev00018': 47.54,
    'Rev00045': 77.00,
}

revTypes = {
    'Rev00016': {'name': 'Petty cash', 'connectedTo': 'Physical'},
    'Rev00013': {'name': 'Debit card', 'connectedTo': 'HDFC'},
    'Rev00015': {'name': 'PhonePe', 'connectedTo': 'ICICI'},
    'Rev00017': {'name': 'Google pay', 'connectedTo': 'SBI'},
    'Rev00020': {'name': 'UPI', 'connectedTo': 'ICICI'},
    'Rev00018': {'name': 'Credit card', 'connectedTo': 'SBI'},
}


def get_rev_name(revId) -> str:
    if revId in revTypes:
        return revTypes[revId]['name']
    return 'Unknown'


def main():
    rev_entries = {}
    for key, value in data.items():
        if key.startswith('Rev'):
            rev_entries[key] = float(value)

    total_revenue = round(sum(rev_entries.values()), 3)
    print(f"Total Revenue: {total_revenue:.3f}")

    labels = [get_rev_name(rev_id) for rev_id in rev_entries]
    values = [round(val, 3) for val in rev_entries.values()]

    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.bar(labels, values, color='#4C78A8', width=0.55)

    ax.set_title('Revenue Breakdown by Payment Mode')
    ax.set_xlabel('Revenue Source')
    ax.set_ylabel('Amount')
    ax.yaxis.set_major_formatter(FormatStrFormatter('%.3f'))
    ax.set_ylim(0, max(values) * 1.15)
    plt.xticks(rotation=20, ha='right')

    for bar, val in zip(bars, values):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + (max(values) * 0.02),
            f"{val:.3f}",
            ha='center',
            va='bottom',
            fontsize=9,
        )

    plt.tight_layout()
    output_path = Path(__file__).resolve().parent / 'revenue_plot.png'
    plt.savefig(output_path, dpi=150)
    plt.close()


if __name__ == '__main__':
    main()
