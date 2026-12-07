"""Exact finite checks of the pointwise kernel comparison in the remark after Lemma 3.1 of the paper."""
from fractions import Fraction as Q


def kernel(real_plus_one, imag, scale):
    t = real_plus_one + scale - 1
    return t / (t * t + imag * imag)


def run():
    scales = [Q(1), Q(9, 4), Q(4), Q(25), Q(256), Q(10**8)]
    ratios = {"low": [], "high": []}
    for scale in scales:
        values = {Q(1), (scale + 1) / 2, scale, scale + Q(1, 100), 2 * scale}
        for a in sorted(values):
            for b in (Q(0), Q(-1, 3), Q(1), Q(3, 2), Q(-2), Q(5), Q(16), Q(10**4), Q(10**15)):
                ratio = kernel(a, b, scale) / kernel(a, b, Q(1))
                if a <= scale and b * b <= scale:
                    assert ratio <= 2
                    ratios["low"].append(ratio)
                if a >= scale:
                    assert ratio <= 2
                    ratios["high"].append(ratio)
    print("region\tcases\tmaximum_ratio_exact")
    for region, values in ratios.items():
        print(f"{region}\t{len(values)}\t{max(values)}")

    # This frequency violates both sufficient hypotheses. It detects a
    # mistaken implementation that assumes a uniform bound at all scales.
    a, b, scale = Q(1), Q(1000), Q(10)
    control = kernel(a, b, scale) / kernel(a, b, Q(1))
    assert a < scale and b * b > scale and control > 2
    print(f"outside_hypotheses\t1\t{control}")


if __name__ == "__main__":
    run()
