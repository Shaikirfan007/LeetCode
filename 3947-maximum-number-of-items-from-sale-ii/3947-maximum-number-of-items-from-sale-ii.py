class Solution(object):
    def maximumSaleItems(self, items, budget):
        items.sort(key=lambda x: x[1])

        max_factor = max(f for f, p in items)

        freq = [0] * (max_factor + 1)

        for factor, price in items:
            freq[factor] += 1

        gain = freq[:]

        for i in range(1, max_factor + 1):
            for j in range(i * 2, max_factor + 1, i):
                gain[i] += freq[j]

        min_price = items[0][1]
        ans = 0

        for factor, price in items:
            extra = gain[factor] - 1

            if price > 2 * min_price:
                break

            take = min(extra, budget // price)

            ans += 2 * take
            budget -= take * price

        ans += budget // min_price

        return ans