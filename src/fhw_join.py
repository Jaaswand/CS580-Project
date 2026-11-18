from src.generic_join import triangle_generic
from src.ghw_join import evaluate_with_bags


def fhw_join(r1, r2, r3, tail_relations):
    triangle = triangle_generic(r1, r2, r3)
    result, bag_stats = evaluate_with_bags(triangle, tail_relations)

    stats = {
        "triangle_size": len(triangle),
        "sizes_after_reduction": bag_stats["sizes_after_reduction"],
        "output_size": len(result)
    }

    return result, stats
