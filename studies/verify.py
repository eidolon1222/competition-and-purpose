"""Verify and replay the exact Competition and Purpose study archives."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import subprocess
import sys
import tempfile
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
HERE = ROOT / "studies"
LEAN_TOOLCHAIN = ROOT / "formal" / "lean-toolchain"
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}
PY = sys.executable
PYTHON_CHECKS = {
    "322": [],  # replay the single-loss cap substitutions
    "321": [],  # replay the continuous spend frontier
    "320": [],  # replay the original-space exact equal-spend optima
    "319": [],  # replay the exact equal-expected-spend comparison
    "318": [],  # replay the exact continuous tolerance curve
    "317": [],  # replay the exact signed outside-mass bounds
    "316": [],  # replay the exact lottery optimal-face and stability audit
    "315": [],  # replay the exact sparse price certificates
    "314": [],  # replay the exact expected-loss lottery
    "313": [],  # replay the exact expected-loss lottery
    "312": [],  # replay exact subgroup loss guards
    "311": [],  # replay exact incumbent training loss allowances
    "310": [],  # replay incumbent-protected fixed-base extensions
    "309": [],  # replay priced fixed-base two-offset extensions
    "308": [],  # replay fixed-base two-offset extensions
    "307": [],  # replay fixed-base one-offset extensions
    "306": [],  # replay census budget decomposition
    "305": [],  # replay fitted structural transfer
    "304": [],  # replay fitted sparse placement libraries
    "303": [],  # replay exact placement-cover strata
    "302": [],  # replay exact placement-family strata
    "301": [],  # replay exact cap-rotation strata
    "300": [],  # replay exact cap-margin strata
    "299": [],  # replay exact shared-prefix strata
    "298": [],  # replay exact pool-feedback strata
    "297": [],  # replay exact feedback-isolation strata
    "296": [],  # replay exact sequential-disclosure strata
    "295": [],  # replay exact frozen-disclosure strata
    "294": [],  # replay exact floor-frontier strata
    "293": [],  # replay exact plan-screen strata
    "292": [],  # replay exact sparse-audit strata
    "291": [],  # replay exact worst-support strata
    "290": [],  # replay exact paired-delta strata
    "289": [],  # replay exact label-weight strata
    "288": [],  # replay exact weighted-floor strata
    "287": [],  # replay exact partial-floor strata
    "286": [],  # replay activation regret ranking
    "285": [],  # replay two-mark repair ranking
    "284": [],  # replay one-bit priority input audit
    "283": [],  # replay score-blind policy comparison
    "282": [],  # replay cross basis regret
    "281": [],  # replay conditional live demand
    "280": [],  # replay forced loss waiver counts
    "279": [],  # replay forced removal coverage
    "278": [],  # replay alternative stock swaps
    "277": [],  # replay permanent stock swaps
    "276": [],  # replay activation clause necessity
    "275": [],  # replay activation gap diagnosis
    "274": [],  # replay all-pair activation screen
    "273": [],  # replay simultaneous activation loads
    "272": [],  # replay activation repair frontier
    "271": [],  # replay uneven activation loads
    "270": [],  # replay minimal reserve coverage
    "269": [],  # replay weighted reserve cost
    "268": [],  # replay active reserve and switching
    "267": [],  # replay partial transfer disclosure
    "266": [],  # replay fixed portfolio and adaptive repair
    "265": [],  # replay partial band transfers
    "264": [],  # replay price-band edge sensitivity
    "263": [],  # replay clause certificates
    "262": [],  # replay paired price-family omissions
    "261": [],  # replay whole price-family omissions
    "260": [],  # replay finite menu-omission capacity
    "259": [],  # replay one-menu removal
    "258": [],  # replay minimum menu portfolios
    "257": [],  # replay outsider menu coverage
    "256": [],  # replay expanded menu support
    "255": [],  # replay payment thresholds
    "254": [],  # replay payment compositions
    "253": [],  # replay occurrence and count
    "252": [],  # replay joint paid/cash buckets
    "251": [],  # replay closing-cash grant scope
    "250": [],  # replay exact-certificate observations
    "249": [],  # replay paired scheduled-quote errors
    "248": [],  # replay bounded scheduled-quote error
    "247": [],  # replay exact quote/ledger field tradeoffs
    "246": [],  # replay partial quote disclosure
    "245": [],  # replay hidden-menu scope
    "244": [],  # replay three-rule report budgets
    "243": [],  # replay second-failure stopping and three-rule reports
    "242": [],  # replay joint balance and presence budgets
    "241": [],  # replay single cash omissions
    "240": [],  # replay the attempt-presence subsets
    "239": [],  # replay the stop-or-skip comparison
    "238": [],  # replay the settlement-day coverage
    "237": [],  # replay the delayed first payment
    "236": [],  # replay the payment observation lattice
    "235": [],  # replay the single payment observation
    "234": [],  # replay the payment-report identification census
    "233": [],  # replay the arrears-order identification audit
    "232": [],  # replay the exact purpose-weight partition
    "231": [],  # replay the feasible three-claim bundles
    "230": [],  # replay matched cash with alternative payment order
    "229": [],  # replay the synthetic prefix cash ledger
    "228": [],  # replay the separate payment admission clocks
    "227": [],  # replay the fixed public-payment as-of evidence
    "226": [],  # close the strict material public switch interval
    "225": [],  # replay occasional public release disclosure
    "224": [],  # replay probability-matched anonymous release labels
    "223": [],  # replay public release-eligibility disclosure
    "222": [],  # replay public post-award cash release rules
    "221": [],  # replay the seat-specific confirmation wallet game
    "220": [],  # replay the exact confirmation cash/price rectangle
    "219": [],  # replay the exact earmarked owner verification wallet
    "218": [],  # replay the exact voluntary confirmation toll line
    "217": [],  # replay the voluntary public confirmation comparison
    "216": [],  # replay the exact partial confirmation line
    "215": [],  # replay the matched confirmation after silence
    "214": [],  # replay the exact informative-silence line
    "213": [],  # replay the matched funding notice silence
    "212": [],  # replay the exact funding-notice error mix
    "211": [],  # replay the matched asymmetric notice errors
    "210": [],  # replay the exact funding notice accuracy line
    "209": [],  # replay the matched noisy funding notice
    "208": [],  # replay the matched grant disclosure timing
    "207": [],  # replay the joint grant and fee triangle
    "206": [],  # replay the cash-one exit fee line
    "205": [],  # replay cash-one refusal and matched fee laws
    "204": [],  # replay the exact grant probability line
    "203": [],  # replay grant-driven waiting and early bidding
    "202": [],  # replay the final auction with actual buyer affordability
    "201": [],  # replay the buyer liquidity and grant accounting
    "200": [],  # replay the buyer reserve eligibility comparison
    "199": [],  # replay the two-odds early support and receipt assignment
    "198": [],  # replay the two-parameter pure H3 certificates
    "197": [],  # replay the two-parameter H5/L arrangement
    "196": [],  # replay the continuous funding line at one fixed fee
    "195": [],  # replay the continuous zero-funding fee edge
    "194": [],  # replay the exact symmetric-price-access H3 game
    "193": [],  # replay the exact intermediate pure continuation game
    "192": [],  # replay the exact terminal bidding and retirement correspondence
    "191": [],  # replay the independently verified physical terminal bank
    "190": [],  # replay the terminal source-state equivalence audit
    "189": [],  # replay the exact prefix-preserving witness cover
    "188": [],  # replay the symmetric early quotes and physical preflight
    "187": [],  # replay the continuous voluntary middle-seller option
    "186": [],  # replay the voluntary middle-seller early option
    "185": [],  # replay the continuous three-seller choices
    "184": [],  # replay the three-seller finite early choices
    "183": [],  # replay the continuous joint early choices
    "182": [],  # replay the third seller early option
    "181": [],  # replay the continuous before-award ranking
    "180": [],  # replay the before-award extra-work choice
    "179": [],  # replay the continuous fee/funding certificate
    "178": [],  # replay the five exact quarter-fee arms
    "177": [],  # replay paired dry cash cost and all matched laws
    "176": [],  # replay paired dry settlement and strategic correspondence
    "175": [],  # run direct and changed native settlement before scoring
    "174": [],  # replay commands and byte comparison are kept together below
    "173": [],  # replay commands and byte comparison are kept together below
    "172": [],  # replay commands and byte comparison are kept together below
    "171": [],  # replay commands and byte comparison are kept together below
    "170": [],  # replay commands and byte comparison are kept together below
    "169": [],  # replay commands and byte comparison are kept together below
    "168": [],  # replay commands and byte comparison are kept together below
    "167": [],  # replay commands and byte comparison are kept together below
    "166": [],  # replay commands and byte comparison are kept together below
    "165": [],  # replay commands and byte comparison are kept together below
    "164": [],  # replay commands and byte comparison are kept together below
    "163": [],  # replay commands and byte comparison are kept together below
    "162": [],  # replay commands and byte comparison are kept together below
    "161": [],  # replay commands and byte comparison are kept together below
    "160": [],  # replay commands and byte comparison are kept together below
    "159": [],  # replay commands and byte comparison are kept together below
    "158": [],  # replay commands and byte comparison are kept together below
    "157": [],  # replay commands and byte comparison are kept together below
    "156": [],  # replay commands and byte comparison are kept together below
    "155": [],  # replay commands and byte comparison are kept together below
    "154": [],  # replay commands and byte comparison are kept together below
    "153": [],  # replay commands and byte comparison are kept together below
    "152": [],  # replay commands and byte comparison are kept together below
    "151": [],  # replay commands and byte comparison are kept together below
    "150": [],  # replay commands and byte comparison are kept together below
    "149": [],  # replay commands and byte comparison are kept together below
    "148": [],  # replay commands and byte comparison are kept together below
    "147": [],  # replay commands and byte comparison are kept together below
    "146": [],  # replay commands and byte comparison are kept together below
    "145": [],  # replay commands and byte comparison are kept together below
    "144": [],  # replay commands and byte comparison are kept together below
    "143": [],  # replay commands and byte comparison are kept together below
    "142": [],  # replay commands and byte comparison are kept together below
    "141": [],  # replay commands and byte comparison are kept together below
    "140": [],  # replay commands and byte comparisons are kept together below
    "138": [],  # replay commands and byte comparisons are kept together below
    "136": [["project136.py", "--out", "post-charge-replayed.json"], ["oracle136.py"]],
    "134": [["solve134.py"], ["oracle134.py"]],
    "132": [["solve132.py"], ["oracle132.py"]],
    "131": [["matched131.py"], ["oracle131.py"]],
    "130": [["terminal130.py"], ["oracle130.py"]],
    "129": [["screen129.py"], ["oracle129.py"]],
    "128": [["account128.py"], ["oracle128.py"]],
    "127": [["ledger127.py"], ["oracle127.py"]],
    "124": [["solve124.py", str(ROOT), "--out", "replayed"],
            ["solve124.py", str(ROOT), "--detail", "0,2,1,1,0,6,2,0"]],
    "122": [["solve122.py"], ["oracle122.py"]],
    "120": [["solve120.py"], ["oracle120.py"]],
    "119": [["solve119.py"], ["oracle119.py"], ["audit_metrics.py"]],
    "116": [["solve116.py"], ["oracle116.py"]],
    "118": [["replay118.py"], ["oracle118.py"]],
    "115": [["replay115.py"], ["oracle115.py"]],
    "113": [["solve113.py"], ["oracle113.py"]],
    "112": [["replay112.py"], ["oracle112.py"]],
    "110": [["solve110.py"], ["oracle110.py"]],
    "109": [["replay109.py"], ["oracle109.py"]],
    "107": [["game107.py", "--verify"], ["check_strategy107.py"]],
    "106": [["replay106.py"]],
    "104": [["solve104.py"], ["hand104.py", "--basis", "BASIS.bin"], ["check_strategy104.py"],
            ["strategy104-oracle-report-check.py"]],
    "102": [["check_physical.py"], ["check_strategy.py"], ["readout102.py"]],
    "100": [["replay_participation.py"], ["oracle_participation.py"]],
    "098": [["solve_price.py"], ["check_strategy.py"], ["check_paths.py", "--worked", "worked-replayed.json"]],
    "097": [["replay_price.py"], ["oracle_price.py"]],
    "010": [["funded_bonus.py"], ["independent_review.py", "."]],
    "011": [["bonus_bands.py"], ["independent_review.py"]],
    "012": [["independent_review.py"]],
    "013": [["effort_substitution.py", "--grid", "replayed-grid.csv"],
            ["independent_review.py", "--check-grid", "grid.csv"]],
    "014": [["matched_joint.py", "--grid", "replayed-grid.csv"],
            ["independent_review.py", "--check-grid", "grid.csv"]],
    "015": [["frontier.py", "--output", "replayed-frontier.json"],
            ["review_json.py", "frontier.json"]],
    "016": [["settlement.py", "--output", "replayed-settlement.json"],
            ["review_json.py", "settlement.json"]],
    "017": [["collection.py", "--output", "replayed-collection.json"],
            ["review_json.py", "collection.json"]],
    "018": [["remedy.py", "--output", "replayed-remedy.json"],
            ["review_json.py", "remedy.json"]],
    "019": [["selective.py", "--output", "replayed-selective.json"],
            ["review_json.py", "selective.json"]],
    "020": [["attempts.py", "--output", "replayed-attempts.json"],
            ["review_json.py", "attempts.json"]],
    "021": [["receipt_audit.py", "--output", "replayed-receipt-audit.json"],
            ["review_json.py", "receipt_audit.json"]],
    "022": [["audit_design.py", "--output", "replayed-audit-design.json"],
            ["review_json.py", "audit_design.json"]],
    "023": [["resolution.py", "--output", "replayed-resolution.json"],
            ["review_json.py", "resolution.json"]],
    "024": [["two_stage.py", "--output", "replayed-two-stage.json"],
            ["review_json.py", "two_stage.json"]],
    "025": [["overlap.py", "--output", "replayed-overlap.json"],
            ["review_json.py", "overlap.json"]],
    "026": [["contract.py", "--output", "replayed-contract.json"],
            ["review_json.py", "contract.json"]],
    "027": [["investments.py", "--output", "replayed-investments.json"],
            ["review_json.py", "investments.json"]],
    "028": [["validation.py", "--output", "replayed-validation.json"],
            ["review_json.py", "validation.json"]],
    "029": [["allocation.py", "--output", "replayed-allocation.json"],
            ["review_json.py", "allocation.json"]],
    "030": [["pilot.py", "--output", "replayed-pilot.json"],
            ["review_json.py", "pilot.json"]],
    "031": [["predictor.py", "--output", "replayed-predictor.json"],
            ["review_json.py", "predictor.json"]],
    "032": [["contrast.py", "--output", "replayed-contrast.json"],
            ["review_json.py", "contrast.json"]],
    "033": [["threshold.py", "--output", "replayed-threshold.json"],
            ["review_json.py", "threshold.json"]],
    "034": [["entry.py", "--output", "replayed-entry.json"],
            ["review_json.py", "entry.json"]],
    "035": [["beliefs.py", "--parent", "odds.csv", "--pin",
             "e4b3a8b1cd91abb587056b1c7562234dab2e79af3ab8cf886bcd675be8063ad4",
             "--output", "replayed-beliefs.json"], ["review_json.py", "beliefs.json"]],
    "036": [["preview.py", "--output", "replayed-preview.json"], ["review_json.py", "preview.json"]],
    "037": [["budget.py", "--output", "replayed-budget.json"], ["review_json.py", "budget.json"]],
    "038": [["reserve.py", "--output", "replayed-reserve.json"], ["review_json.py", "reserve.json"]],
    "039": [["quota.py", "--output", "replayed-quota.json"], ["review_json.py", "quota.json"]],
    "040": [["notice.py", "--output", "replayed-notice.json"], ["review_json.py", "notice.json"]],
    "041": [["map_policy.py", "--output", "replayed-map.json"], ["review_json.py", "map.json"]],
    "050": [["review.py", "--output", "replayed-review.json"], ["review_json.py", "review.json"]],
    "051": [["denial.py", "--output", "replayed-denial.json"], ["denial_json.py", "denial.json"]],
    "052": [["selective.py", "--output", "replayed-selective-review.json"], ["review_json.py", "selective.json"]],
    "053": [["regret.py", "--output", "replayed-regret.json"], ["review_json.py", "regret.json"]],
    "095": [["solve.py"], ["review_strategy.py"], ["review_paths.py", "--worked", "worked-replayed.json"]],
    "094": [["replay_second.py"], ["oracle_second.py"]],
    "092": [["solve_cost.py"], ["review_strategy.py"], ["review_paths.py"]],
    "090": [["solve.py"], ["review_strategy.py"], ["review_paths.py"], ["readout.py"]],
    "088": [["replay_ledger.py"], ["oracle.py", "fixtures.json", "report.json"]],
    "086": [["replay_gates.py", "gates.json"], ["review_gates.py", "gates.json"]],
    "085": [["replay_regret.py", "regret.json"], ["review_regret.py", "regret.json"]],
    "084": [["replay_intensity.py", "intensity.json"], ["review_intensity.py", "intensity.json"]],
    "083": [["replay_projections.py", "projections.json"], ["review_projections.py", "projections.json"]],
    "082": [["replay_quartet.py", "quartet.json"], ["review_quartet.py", "quartet.json"]],
    "081": [["replay_inverse.py", "inverse.json"], ["review_inverse.py", "inverse.json"]],
    "080": [["replay_relief.py", "relief.json"], ["review_relief.py", "relief.json"]],
    "079": [["replay_attribution.py", "attribution.json"], ["review_attribution.py", "attribution.json"]],
    "078": [["replay_identities.py", "identities.json"], ["review_identities.py", "identities.json"]],
    "077": [["replay_excess.py", "excess.json"], ["review_excess.py", "excess.json"]],
    "076": [["replay_pooled.py", "pooled.json"], ["review_pooled.py", "pooled.json"]],
    "075": [["replay_frontier.py", "frontier.json"], ["review_frontier.py", "frontier.json"]],
    "074": [["replay_retained.py", "retained.json"], ["review_retained.py", "retained.json"]],
    "073": [["replay_threshold.py", "threshold.json"], ["review_threshold.py", "threshold.json"]],
    "072": [["replay_guards.py", "guard.json"], ["review_guards.py", "guard.json"]],
    "071": [["replay_reoptimized.py", "reoptimized.json"], ["review_reoptimized.py", "reoptimized.json"]],
    "070": [["replay_fees.py", "fees.json"], ["review_fees.py", "fees.json"]],
    "069": [["replay_counts.py", "counts.json"], ["review_counts.py", "counts.json"]],
    "068": [["replay_allowance.py", "allowance.json"], ["review_allowance.py", "allowance.json"]],
    "067": [["replay_equal.py", "equal.json"], ["review_equal.py", "equal.json"]],
    "066": [["replay_ideals.py", "ideals.json"], ["review_ideals.py", "ideals.json"]],
    "065": [["replay_face.py", "face.json"], ["review_face.py", "face.json"]],
    "064": [["replay_summary.py", "uncertain.json"], ["review_json.py", "uncertain.json"]],
    "063": [["optional.py", "--output", "replayed-optional.json"], ["review_json.py", "optional.json"]],
    "062": [["adaptive.py", "--output", "replayed-adaptive.json"], ["review_json.py", "adaptive.json"]],
    "061": [["budget.py", "--output", "replayed-budget.json"], ["review_json.py", "budget.json"]],
    "060": [["validation.py", "--output", "replayed-validation.json"], ["review_json.py", "validation.json"]],
    "059": [["ambiguity.py", "--output", "replayed-ambiguity.json"], ["review_json.py", "ambiguity.json"]],
    "058": [["directional.py", "--output", "replayed-directional.json"], ["review_json.py", "directional.json"]],
    "057": [["certificate.py", "--output", "replayed-certificate.json"], ["review_json.py", "certificate.json"]],
    "056": [["selection.py", "--output", "replayed-selection.json"], ["review_json.py", "selection.json"]],
    "055": [["joint.py", "--output", "replayed-joint.json"], ["review_json.py", "joint.json"]],
    "054": [["clocks.py", "--output", "replayed-clocks.json"], ["review_json.py", "clocks.json"]],
    "049": [["setup.py", "--output", "replayed-setup.json"], ["review_json.py", "setup.json"]],
    "048": [["provider.py", "--output", "replayed-provider.json"], ["review_json.py", "provider.json"]],
    "047": [["price.py", "--output", "replayed-price.json"], ["review_json.py", "price.json"]],
    "046": [["noisy.py", "--output", "replayed-noisy.json"], ["review_json.py", "noisy.json"]],
    "045": [["notice.py", "--output", "replayed-notice.json"], ["review_json.py", "notice.json"]],
    "044": [["stage.py", "--output", "replayed-stage.json"], ["review_json.py", "stage.json"]],
    "043": [["award.py", "--output", "replayed-award.json"], ["review_json.py", "award.json"]],
    "042": [["blind.py", "--output", "replayed-blind.json"], ["review_json.py", "blind.json"]],
}


def require(passed, message):
    if not passed:
        raise ValueError(message)


def sha(body):
    return hashlib.sha256(body).hexdigest()


def run(args, cwd, env=None, *, timeout=None):
    p = subprocess.run(args, cwd=cwd, env=env, check=False, timeout=timeout,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if p.returncode:
        raise RuntimeError(f"{' '.join(map(str, args))} failed:\n{p.stdout.decode(errors='replace')}")
    return p.stdout


def unpack(item, dst):
    name = item["archive"]
    require(name == Path(name).name and name.endswith(".zip"), f"Invalid archive name: {name}")
    path = HERE / "archives" / name
    body = path.read_bytes()
    require(len(body) == item["bytes"] and sha(body) == item["sha256"], f"Archive mismatch: {name}")
    with ZipFile(path) as z:
        infos = z.infolist()
        require(len(infos) <= 40 and sum(i.file_size for i in infos) <= 4_000_000,
                f"Archive budget exceeded: {name}")
        if item["run"] == "100":
            require(len(infos) <= 38 and sum(i.file_size for i in infos) <= 2_500_000,
                    "CP100 registered archive budget exceeded")
        if item["run"] == "102":
            require(len(infos) <= 38, "CP102 registered member budget exceeded")
        if item["run"] in {"106", "107", "109", "110", "112", "113", "115", "116", "118", "119", "120", "122", "127", "128", "129", "130", "131", "132", "134", "136", "138", "140", "141", "142", "143", "144", "145", "146", "147"}:
            require(len(infos) <= 38 and sum(i.file_size for i in infos) <= 1_600_000,
                    f"CP{item['run']} registered archive budget exceeded")
        if item["run"] in {"148", "149", "150", "151", "152", "153", "154", "155", "156", "157", "158", "159", "160", "161", "162", "163", "164", "165", "166", "167", "168", "169", "170", "171", "172", "173", "174", "175", "176", "177", "178", "179", "180", "181", "182", "183", "184", "185", "186", "187", "188", "189", "190", "191", "192", "193", "194", "195", "196", "197", "198", "199", "200", "201", "202", "203", "204", "205", "206", "207", "208", "209", "210", "211", "212", "213", "214", "215", "216", "217", "218", "219", "220", "221", "222", "223", "224", "225", "226", "227", "228", "229", "230", "231", "232", "233", "234", "235", "236", "237", "238", "239", "240", "241", "242", "243", "244", "245", "246", "247", "248", "249", "250", "251", "252", "253", "254", "255", "256", "257", "258", "259", "260", "261", "262", "263", "264", "265", "266", "267", "268", "269", "270", "271", "272", "273", "274", "275", "276", "277", "278", "279", "280", "281", "282", "283", "284", "285", "286", "287", "288", "289", "290", "291", "292", "293", "294", "295", "296", "297", "298", "299", "300", "301", "302", "303", "304", "305", "306", "307", "308", "309", "310", "311", "312", "313", "314", "315", "316", "317", "318", "319", "320", "321", "322"}:
            require(sum(i.file_size for i in infos) <= 1_200_000, f"CP{item['run']} archive size budget exceeded")
        if item["run"] in {"146", "147", "148", "149", "150", "151", "152", "153", "154", "155", "156", "157", "158", "159", "160", "161", "162", "163", "164", "165", "166", "167", "168", "169", "170", "171", "172", "173", "174", "175", "176", "177", "178", "179", "180", "181", "182", "183", "184", "185", "186", "187", "188", "189", "190", "191", "192", "193", "194", "195", "196", "197", "198", "199", "200", "201", "202", "203", "204", "205", "206", "207", "208", "209", "210", "211", "212", "213", "214", "215", "216", "217", "218", "219", "220", "221", "222", "223", "224", "225", "226", "227", "228", "229", "230", "231", "232", "233", "234", "235", "236", "237", "238", "239", "240", "241", "242", "243", "244", "245", "246", "247", "248", "249", "250", "251", "252", "253", "254", "255", "256", "257", "258", "259", "260", "261", "262", "263", "264", "265", "266", "267", "268", "269", "270", "271", "272", "273", "274", "275", "276", "277", "278", "279", "280", "281", "282", "283", "284", "285", "286", "287", "288", "289", "290", "291", "292", "293", "294", "295", "296", "297", "298", "299", "300", "301", "302", "303", "304", "305", "306", "307", "308", "309", "310", "311", "312", "313", "314", "315", "316", "317", "318", "319", "320", "321", "322"}:
            require(path.stat().st_size <= 100_000, f"CP{item['run']} compressed archive budget exceeded")
        if item["run"] == "104":
            require(sum(i.file_size for i in infos) <= 1_600_000,
                    "CP104 registered uncompressed byte budget exceeded")
        seen = set()
        for i in infos:
            p = PurePosixPath(i.filename)
            kind = stat.S_IFMT(i.external_attr >> 16)
            require(p.parts and not p.is_absolute() and ".." not in p.parts
                    and "\\" not in i.filename and kind in (0, stat.S_IFREG, stat.S_IFDIR)
                    and p not in seen, f"Unsafe or repeated archive entry: {i.filename}")
            seen.add(p)
        z.extractall(dst)
    if item["run"] == "322":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-322.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-322.json",
            "REGISTRATION-322.md",
            "REPORT-322.json",
            "Relax.lean",
            "RelaxAudit.lean",
            "SHA256SUMS",
            "cp320_lp.py",
            "docs/single-loss-cap-relief.md",
            "prompts/322-next-research-step.md",
            "relief322.py",
            "solve322.py",
            "test_oracle322.py",
            "test_relax.lean",
            "test_relief322.py",
        }, "Unexpected CP322 archive contents")
    if item["run"] == "321":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-321.md",
            "LEAN-AUDIT.txt",
            "Line.lean",
            "LineAudit.lean",
            "REGISTRATION-321.json",
            "REGISTRATION-321.md",
            "REPORT-321.json",
            "SHA256SUMS",
            "cp320_lp.py",
            "docs/spend-departure-frontier.md",
            "frontier321.py",
            "prompts/321-next-research-step.md",
            "solve321.py",
            "test_frontier321.py",
            "test_line.lean",
            "test_oracle321.py",
        }, "Unexpected CP321 archive contents")
    if item["run"] == "320":
        require({p.as_posix() for p in seen} == {
            "Dual.lean",
            "DualAudit.lean",
            "EXECUTION-320.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-320.json",
            "REGISTRATION-320.md",
            "REPORT-320.json",
            "SHA256SUMS",
            "cp320_lp.py",
            "docs/exact-equal-spend.md",
            "prompts/320-next-research-step.md",
            "solve320.py",
            "test_dual.lean",
            "test_oracle320.py",
            "test_spend320.py",
        }, "Unexpected CP320 archive contents")
    if item["run"] == "319":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-319.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-319.json",
            "REGISTRATION-319.md",
            "REPORT-319.json",
            "SHA256SUMS",
            "Spend.lean",
            "SpendAudit.lean",
            "docs/equal-expected-spend.md",
            "oracle319.py",
            "prompts/319-next-research-step.md",
            "solve319.py",
            "test_oracle319.py",
            "test_spend.lean",
            "test_spend319.py",
        }, "Unexpected CP319 archive contents")
    if item["run"] == "318":
        require({p.as_posix() for p in seen} == {
            "Blend.lean",
            "BlendAudit.lean",
            "EXECUTION-318.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-318.json",
            "REGISTRATION-318.md",
            "REPORT-318.json",
            "SHA256SUMS",
            "docs/continuous-tolerance-curve.md",
            "oracle318.py",
            "prompts/318-next-research-step.md",
            "solve318.py",
            "test_blend.lean",
            "test_blend318.py",
            "test_oracle318.py",
        }, "Unexpected CP318 archive contents")
    if item["run"] == "317":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-317.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-317.json",
            "REGISTRATION-317.md",
            "REPORT-317.json",
            "SHA256SUMS",
            "Signed.lean",
            "SignedAudit.lean",
            "docs/sharp-outside-mass.md",
            "oracle317.py",
            "prompts/317-next-research-step.md",
            "solve317.py",
            "test_oracle317.py",
            "test_signed.lean",
            "test_signed317.py",
        }, "Unexpected CP317 archive contents")
    if item["run"] == "316":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-316.md",
            "Gap.lean",
            "GapAudit.lean",
            "LEAN-AUDIT.txt",
            "REGISTRATION-316.json",
            "REGISTRATION-316.md",
            "REPORT-316.json",
            "SHA256SUMS",
            "docs/optimal-lottery-stability.md",
            "oracle316.py",
            "prompts/316-next-research-step.md",
            "solve316.py",
            "test_gap.lean",
            "test_gap316.py",
            "test_oracle316.py",
        }, "Unexpected CP316 archive contents")
    if item["run"] == "315":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-315.md",
            "LEAN-AUDIT.txt",
            "Prices.lean",
            "PricesAudit.lean",
            "REGISTRATION-315.json",
            "REGISTRATION-315.md",
            "REPORT-315.json",
            "SHA256SUMS",
            "docs/sparse-price-certificates.md",
            "oracle315.py",
            "prompts/315-next-research-step.md",
            "solve315.py",
            "test_oracle315.py",
            "test_prices.lean",
            "test_prices315.py",
        }, "Unexpected CP315 archive contents")
    if item["run"] == "314":
        require({p.as_posix() for p in seen} == {
            "Chance.lean",
            "ChanceAudit.lean",
            "EXECUTION-314.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-314.json",
            "REGISTRATION-314.md",
            "REPORT-314.json",
            "SHA256SUMS",
            "docs/chance-capped-lottery.md",
            "oracle314.py",
            "prompts/314-next-research-step.md",
            "solve314.py",
            "test_chance.lean",
            "test_chance314.py",
            "test_oracle314.py",
        }, "Unexpected CP314 archive contents")
    if item["run"] == "313":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-313.md",
            "LEAN-AUDIT.txt",
            "Mix.lean",
            "MixAudit.lean",
            "REGISTRATION-313.json",
            "REGISTRATION-313.md",
            "REPORT-313.json",
            "SHA256SUMS",
            "docs/two-pair-loss-lottery.md",
            "oracle313.py",
            "prompts/313-next-research-step.md",
            "solve313.py",
            "test_mix.lean",
            "test_mix313.py",
            "test_oracle313.py",
        }, "Unexpected CP313 archive contents")
    if item["run"] == "312":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-312.md",
            "LEAN-AUDIT.txt",
            "Local.lean",
            "LocalAudit.lean",
            "REGISTRATION-312.json",
            "REGISTRATION-312.md",
            "REPORT-312.json",
            "SHA256SUMS",
            "docs/subgroup-loss-guard.md",
            "oracle312.py",
            "prompts/312-next-research-step.md",
            "solve312.py",
            "test_local.lean",
            "test_local312.py",
            "test_oracle312.py",
        }, "Unexpected CP312 archive contents")
    if item["run"] == "311":
        require({p.as_posix() for p in seen} == {
            "Allow.lean",
            "AllowAudit.lean",
            "EXECUTION-311.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-311.json",
            "REGISTRATION-311.md",
            "REPORT-311.json",
            "SHA256SUMS",
            "docs/offset-loss-allowance.md",
            "oracle311.py",
            "prompts/311-next-research-step.md",
            "solve311.py",
            "test_allow.lean",
            "test_allow311.py",
            "test_oracle311.py",
        }, "Unexpected CP311 archive contents")
    if item["run"] == "310":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-310.md",
            "LEAN-AUDIT.txt",
            "Protect.lean",
            "ProtectAudit.lean",
            "REGISTRATION-310.json",
            "REGISTRATION-310.md",
            "REPORT-310.json",
            "SHA256SUMS",
            "docs/protected-offset-repair.md",
            "oracle310.py",
            "prompts/310-next-research-step.md",
            "solve310.py",
            "test_oracle310.py",
            "test_protect.lean",
            "test_protect310.py",
        }, "Unexpected CP310 archive contents")
    if item["run"] == "309":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-309.md",
            "LEAN-AUDIT.txt",
            "Price.lean",
            "PriceAudit.lean",
            "REGISTRATION-309.json",
            "REGISTRATION-309.md",
            "REPORT-309.json",
            "SHA256SUMS",
            "docs/priced-offset-repair.md",
            "oracle309.py",
            "prompts/309-next-research-step.md",
            "solve309.py",
            "test_oracle309.py",
            "test_price.lean",
            "test_price309.py",
        }, "Unexpected CP309 archive contents")
    if item["run"] == "308":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-308.md",
            "LEAN-AUDIT.txt",
            "Pair.lean",
            "PairAudit.lean",
            "REGISTRATION-308.json",
            "REGISTRATION-308.md",
            "REPORT-308.json",
            "SHA256SUMS",
            "docs/two-offset-repair.md",
            "oracle308.py",
            "prompts/308-next-research-step.md",
            "solve308.py",
            "test_oracle308.py",
            "test_pair.lean",
            "test_pair308.py",
        }, "Unexpected CP308 archive contents")
    if item["run"] == "307":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-307.md",
            "Kit.lean",
            "KitAudit.lean",
            "LEAN-AUDIT.txt",
            "REGISTRATION-307.json",
            "REGISTRATION-307.md",
            "REPORT-307.json",
            "SHA256SUMS",
            "docs/one-offset-repair.md",
            "oracle307.py",
            "prompts/307-next-research-step.md",
            "solve307.py",
            "test_extension307.py",
            "test_kit.lean",
            "test_oracle307.py",
        }, "Unexpected CP307 archive contents")
    if item["run"] == "306":
        require({p.as_posix() for p in seen} == {
            "Budget.lean",
            "BudgetAudit.lean",
            "EXECUTION-306.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-306.json",
            "REGISTRATION-306.md",
            "REPORT-306.json",
            "SHA256SUMS",
            "docs/budget-misses.md",
            "oracle306.py",
            "prompts/306-next-research-step.md",
            "solve306.py",
            "test_budget.lean",
            "test_budget306.py",
            "test_oracle306.py",
        }, "Unexpected CP306 archive contents")
    if item["run"] == "305":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-305.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-305.json",
            "REGISTRATION-305.md",
            "REPORT-305.json",
            "SHA256SUMS",
            "Transfer.lean",
            "TransferAudit.lean",
            "docs/structure-transfer.md",
            "oracle305.py",
            "prompts/305-next-research-step.md",
            "solve305.py",
            "test_oracle305.py",
            "test_transfer.lean",
            "test_transfer305.py",
        }, "Unexpected CP305 archive contents")
    if item["run"] == "304":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-304.md",
            "LEAN-AUDIT.txt",
            "Library.lean",
            "LibraryAudit.lean",
            "REGISTRATION-304.json",
            "REGISTRATION-304.md",
            "REPORT-304.json",
            "SHA256SUMS",
            "docs/sparse-library.md",
            "oracle304.py",
            "prompts/304-next-research-step.md",
            "solve304.py",
            "test_library.lean",
            "test_library304.py",
            "test_oracle304.py",
        }, "Unexpected CP304 archive contents")
    if item["run"] == "303":
        require({p.as_posix() for p in seen} == {
            "Cover.lean",
            "CoverAudit.lean",
            "EXECUTION-303.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-303.json",
            "REGISTRATION-303.md",
            "REPORT-303.json",
            "SHA256SUMS",
            "docs/placement-cover.md",
            "oracle303.py",
            "prompts/303-next-research-step.md",
            "solve303.py",
            "test_cover.lean",
            "test_cover303.py",
            "test_oracle303.py",
        }, "Unexpected CP303 archive contents")
    if item["run"] == "302":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-302.md",
            "LEAN-AUDIT.txt",
            "Placement.lean",
            "PlacementAudit.lean",
            "REGISTRATION-302.json",
            "REGISTRATION-302.md",
            "REPORT-302.json",
            "SHA256SUMS",
            "docs/placement-family.md",
            "oracle302.py",
            "prompts/302-next-research-step.md",
            "replay_cache302.py",
            "solve302.py",
            "test_replay_cache302.py",
            "test_oracle302.py",
            "test_placement.lean",
            "test_placement302.py",
        }, "Unexpected CP302 archive contents")
    if item["run"] == "301":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-301.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-301.json",
            "REGISTRATION-301.md",
            "REPORT-301.json",
            "Rotation.lean",
            "RotationAudit.lean",
            "SHA256SUMS",
            "docs/cap-rotation.md",
            "oracle301.py",
            "prompts/301-next-research-step.md",
            "solve301.py",
            "test_oracle301.py",
            "test_rotation.lean",
            "test_rotation301.py",
        }, "Unexpected CP301 archive contents")
    if item["run"] == "300":
        require({p.as_posix() for p in seen} == {
            "CapMargin.lean",
            "CapMarginAudit.lean",
            "EXECUTION-300.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-300.json",
            "REGISTRATION-300.md",
            "REPORT-300.json",
            "SHA256SUMS",
            "docs/cap-margin.md",
            "oracle300.py",
            "prompts/300-next-research-step.md",
            "solve300.py",
            "test_capmargin.lean",
            "test_capmargin300.py",
            "test_oracle300.py",
        }, "Unexpected CP300 archive contents")
    if item["run"] == "299":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-299.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-299.json",
            "REGISTRATION-299.md",
            "REPORT-299.json",
            "SHA256SUMS",
            "SharedPrefix.lean",
            "SharedPrefixAudit.lean",
            "docs/shared-prefix.md",
            "oracle299.py",
            "prompts/299-next-research-step.md",
            "solve299.py",
            "test_oracle299.py",
            "test_sharedprefix.lean",
            "test_sharedprefix299.py",
        }, "Unexpected CP299 archive contents")
    if item["run"] == "298":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-298.md",
            "LEAN-AUDIT.txt",
            "PoolFeedback.lean",
            "PoolFeedbackAudit.lean",
            "REGISTRATION-298.json",
            "REGISTRATION-298.md",
            "REPORT-298.json",
            "SHA256SUMS",
            "docs/pool-feedback.md",
            "oracle298.py",
            "prompts/298-next-research-step.md",
            "solve298.py",
            "test_oracle298.py",
            "test_poolfeedback.lean",
            "test_poolfeedback298.py",
        }, "Unexpected CP298 archive contents")
    if item["run"] == "297":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-297.md",
            "Freeze.lean",
            "FreezeAudit.lean",
            "LEAN-AUDIT.txt",
            "REGISTRATION-297.json",
            "REGISTRATION-297.md",
            "REPORT-297.json",
            "SHA256SUMS",
            "docs/feedback-isolation.md",
            "oracle297.py",
            "prompts/297-next-research-step.md",
            "solve297.py",
            "test_freeze297.py",
        }, "Unexpected CP297 archive contents")
    if item["run"] == "296":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-296.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-296.json",
            "REGISTRATION-296.md",
            "REPORT-296.json",
            "SHA256SUMS",
            "Sequential.lean",
            "SequentialAudit.lean",
            "docs/sequential-disclosure.md",
            "oracle296.py",
            "prompts/296-next-research-step.md",
            "solve296.py",
            "test_sequential296.py",
        }, "Unexpected CP296 archive contents")
    if item["run"] == "295":
        require({p.as_posix() for p in seen} == {
            "Disclosure.lean",
            "DisclosureAudit.lean",
            "EXECUTION-295.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-295.json",
            "REGISTRATION-295.md",
            "REPORT-295.json",
            "SHA256SUMS",
            "docs/frozen-disclosure.md",
            "oracle295.py",
            "prompts/295-next-research-step.md",
            "solve295.py",
            "test_disclosure295.py",
        }, "Unexpected CP295 archive contents")
    if item["run"] == "294":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-294.md",
            "FloorFrontier.lean",
            "FloorFrontierAudit.lean",
            "LEAN-AUDIT.txt",
            "REGISTRATION-294.json",
            "REGISTRATION-294.md",
            "REPORT-294.json",
            "SHA256SUMS",
            "docs/floor-frontier.md",
            "oracle294.py",
            "prompts/294-next-research-step.md",
            "solve294.py",
            "test_floorfrontier294.py",
        }, "Unexpected CP294 archive contents")
    if item["run"] == "293":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-293.md",
            "LEAN-AUDIT.txt",
            "PlanScreen.lean",
            "PlanScreenAudit.lean",
            "REGISTRATION-293.json",
            "REGISTRATION-293.md",
            "REPORT-293.json",
            "SHA256SUMS",
            "docs/plan-screen.md",
            "oracle293.py",
            "prompts/293-next-research-step.md",
            "solve293.py",
            "test_planscreen293.py",
        }, "Unexpected CP293 archive contents")
    if item["run"] == "292":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-292.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-292.json",
            "REGISTRATION-292.md",
            "REPORT-292.json",
            "SHA256SUMS",
            "SparseAudit.lean",
            "SparseAuditAudit.lean",
            "docs/sparse-audit.md",
            "oracle292.py",
            "prompts/292-next-research-step.md",
            "solve292.py",
            "test_sparseaudit292.py",
        }, "Unexpected CP292 archive contents")
    if item["run"] == "291":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-291.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-291.json",
            "REGISTRATION-291.md",
            "REPORT-291.json",
            "SHA256SUMS",
            "WorstSet.lean",
            "WorstSetAudit.lean",
            "docs/worst-support.md",
            "oracle291.py",
            "prompts/291-next-research-step.md",
            "solve291.py",
            "test_worstset291.py",
        }, "Unexpected CP291 archive contents")
    if item["run"] == "290":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-290.md",
            "LEAN-AUDIT.txt",
            "PairedDelta.lean",
            "PairedDeltaAudit.lean",
            "REGISTRATION-290.json",
            "REGISTRATION-290.md",
            "REPORT-290.json",
            "SHA256SUMS",
            "docs/paired-delta.md",
            "oracle290.py",
            "prompts/290-next-research-step.md",
            "solve290.py",
            "test_paireddelta290.py",
        }, "Unexpected CP290 archive contents")
    if item["run"] == "289":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-289.md",
            "LEAN-AUDIT.txt",
            "LabelWeight.lean",
            "LabelWeightAudit.lean",
            "REGISTRATION-289.json",
            "REGISTRATION-289.md",
            "REPORT-289.json",
            "SHA256SUMS",
            "docs/label-weight.md",
            "oracle289.py",
            "prompts/289-next-research-step.md",
            "solve289.py",
            "test_labelweight289.py",
        }, "Unexpected CP289 archive contents")
    if item["run"] == "288":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-288.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-288.json",
            "REGISTRATION-288.md",
            "REPORT-288.json",
            "SHA256SUMS",
            "WeightFloor.lean",
            "WeightFloorAudit.lean",
            "docs/weighted-floor.md",
            "oracle288.py",
            "prompts/288-next-research-step.md",
            "solve288.py",
            "test_weightfloor288.py",
        }, "Unexpected CP288 archive contents")
    if item["run"] == "287":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-287.md",
            "LEAN-AUDIT.txt",
            "PartFloor.lean",
            "PartFloorAudit.lean",
            "REGISTRATION-287.json",
            "REGISTRATION-287.md",
            "REPORT-287.json",
            "SHA256SUMS",
            "docs/partial-floor.md",
            "oracle287.py",
            "prompts/287-next-research-step.md",
            "solve287.py",
            "test_partfloor287.py",
        }, "Unexpected CP287 archive contents")
    if item["run"] == "286":
        require({p.as_posix() for p in seen} == {
            "ActRegret.lean",
            "ActRegretAudit.lean",
            "EXECUTION-286.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-286.json",
            "REGISTRATION-286.md",
            "REPORT-286.json",
            "SHA256SUMS",
            "docs/activation-regret.md",
            "oracle286.py",
            "prompts/286-next-research-step.md",
            "solve286.py",
            "test_actreg286.py",
        }, "Unexpected CP286 archive contents")
    if item["run"] == "285":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-285.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-285.json",
            "REGISTRATION-285.md",
            "REPORT-285.json",
            "SHA256SUMS",
            "TwoMark.lean",
            "TwoMarkAudit.lean",
            "docs/two-mark-repair.md",
            "oracle285.py",
            "prompts/285-next-research-step.md",
            "solve285.py",
            "test_twomark285.py",
        }, "Unexpected CP285 archive contents")
    if item["run"] == "284":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-284.md",
            "LEAN-AUDIT.txt",
            "MarkNoise.lean",
            "MarkNoiseAudit.lean",
            "REGISTRATION-284.json",
            "REGISTRATION-284.md",
            "REPORT-284.json",
            "SHA256SUMS",
            "docs/mistaken-marks.md",
            "oracle284.py",
            "prompts/284-next-research-step.md",
            "solve284.py",
            "test_noise284.py",
        }, "Unexpected CP284 archive contents")
    if item["run"] == "283":
        require({p.as_posix() for p in seen} == {
            "BlindTie.lean",
            "BlindTieAudit.lean",
            "EXECUTION-283.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-283.json",
            "REGISTRATION-283.md",
            "REPORT-283.json",
            "SHA256SUMS",
            "docs/score-blind-tiebreaks.md",
            "oracle283.py",
            "prompts/283-next-research-step.md",
            "solve283.py",
            "test_blind283.py",
        }, "Unexpected CP283 archive contents")
    if item["run"] == "282":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-282.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-282.json",
            "REGISTRATION-282.md",
            "REPORT-282.json",
            "RegretCore.lean",
            "RegretCoreAudit.lean",
            "SHA256SUMS",
            "docs/cross-basis-regret.md",
            "oracle282.py",
            "prompts/282-next-research-step.md",
            "solve282.py",
            "test_regret282.py",
        }, "Unexpected CP282 archive contents")
    if item["run"] == "281":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-281.md",
            "LEAN-AUDIT.txt",
            "LiveBasis.lean",
            "LiveBasisAudit.lean",
            "REGISTRATION-281.json",
            "REGISTRATION-281.md",
            "REPORT-281.json",
            "SHA256SUMS",
            "docs/conditional-live-demand.md",
            "oracle281.py",
            "prompts/281-next-research-step.md",
            "solve281.py",
            "test_live281.py",
        }, "Unexpected CP281 archive contents")
    if item["run"] == "280":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-280.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-280.json",
            "REGISTRATION-280.md",
            "REPORT-280.json",
            "SHA256SUMS",
            "WaiverCore.lean",
            "WaiverCoreAudit.lean",
            "docs/forced-loss-waiver-counts.md",
            "oracle280.py",
            "prompts/280-next-research-step.md",
            "solve280.py",
            "test_waiver280.py",
        }, "Unexpected CP280 archive contents")
    if item["run"] == "279":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-279.md",
            "ExposedCover.lean",
            "ExposedCoverAudit.lean",
            "LEAN-AUDIT.txt",
            "REGISTRATION-279.json",
            "REGISTRATION-279.md",
            "REPORT-279.json",
            "SHA256SUMS",
            "docs/forced-removal-coverage.md",
            "oracle279.py",
            "prompts/279-next-research-step.md",
            "solve279.py",
            "test_exposed279.py",
        }, "Unexpected CP279 archive contents")
    if item["run"] == "278":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-278.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-278.json",
            "REGISTRATION-278.md",
            "REPORT-278.json",
            "SHA256SUMS",
            "SwapFront.lean",
            "SwapFrontAudit.lean",
            "docs/alternative-stock-swaps.md",
            "oracle278.py",
            "prompts/278-next-research-step.md",
            "solve278.py",
            "test_expand278.py",
        }, "Unexpected CP278 archive contents")
    if item["run"] == "277":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-277.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-277.json",
            "REGISTRATION-277.md",
            "REPORT-277.json",
            "SHA256SUMS",
            "StockSwap.lean",
            "StockSwapAudit.lean",
            "docs/permanent-stock-swaps.md",
            "oracle277.py",
            "prompts/277-next-research-step.md",
            "solve277.py",
            "test_swap277.py",
        }, "Unexpected CP277 archive contents")
    if item["run"] == "276":
        require({p.as_posix() for p in seen} == {
            "ClauseNeed.lean",
            "ClauseNeedAudit.lean",
            "EXECUTION-276.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-276.json",
            "REGISTRATION-276.md",
            "REPORT-276.json",
            "SHA256SUMS",
            "docs/activation-clause-necessity.md",
            "oracle276.py",
            "prompts/276-next-research-step.md",
            "solve276.py",
            "test_clause276.py",
        }, "Unexpected CP276 archive contents")
    if item["run"] == "275":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-275.md",
            "FiberGap.lean",
            "FiberGapAudit.lean",
            "LEAN-AUDIT.txt",
            "REGISTRATION-275.json",
            "REGISTRATION-275.md",
            "REPORT-275.json",
            "SHA256SUMS",
            "docs/activation-gap-diagnosis.md",
            "oracle275.py",
            "prompts/275-next-research-step.md",
            "solve275.py",
            "test_fiber275.py",
        }, "Unexpected CP275 archive contents")
    if item["run"] == "274":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-274.md",
            "LEAN-AUDIT.txt",
            "PairScreen.lean",
            "PairScreenAudit.lean",
            "REGISTRATION-274.json",
            "REGISTRATION-274.md",
            "REPORT-274.json",
            "SHA256SUMS",
            "docs/all-pair-activation-screen.md",
            "oracle274.py",
            "prompts/274-next-research-step.md",
            "solve274.py",
            "test_pair274.py",
        }, "Unexpected CP274 archive contents")
    if item["run"] == "273":
        require({p.as_posix() for p in seen} == {
            "DualLoad.lean",
            "DualLoadAudit.lean",
            "EXECUTION-273.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-273.json",
            "REGISTRATION-273.md",
            "REPORT-273.json",
            "SHA256SUMS",
            "docs/simultaneous-activation-load.md",
            "oracle273.py",
            "prompts/273-next-research-step.md",
            "solve273.py",
            "test_dual273.py",
        }, "Unexpected CP273 archive contents")
    if item["run"] == "272":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-272.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-272.json",
            "REGISTRATION-272.md",
            "REPORT-272.json",
            "RepairCore.lean",
            "RepairCoreAudit.lean",
            "SHA256SUMS",
            "docs/activation-repair-frontier.md",
            "oracle272.py",
            "prompts/272-next-research-step.md",
            "solve272.py",
            "test_repair272.py",
        }, "Unexpected CP272 archive contents")
    if item["run"] == "271":
        require({p.as_posix() for p in seen} == {
            "ActiveLoad.lean",
            "ActiveLoadAudit.lean",
            "EXECUTION-271.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-271.json",
            "REGISTRATION-271.md",
            "REPORT-271.json",
            "SHA256SUMS",
            "docs/uneven-activation-load.md",
            "oracle271.py",
            "prompts/271-next-research-step.md",
            "solve271.py",
            "test_active271.py",
        }, "Unexpected CP271 archive contents")
    if item["run"] == "270":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-270.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-270.json",
            "REGISTRATION-270.md",
            "REPORT-270.json",
            "ReserveCore.lean",
            "ReserveCoreAudit.lean",
            "SHA256SUMS",
            "docs/minimal-reserve-coverage.md",
            "oracle270.py",
            "prompts/270-next-research-step.md",
            "solve270.py",
            "test_core270.py",
        }, "Unexpected CP270 archive contents")
    if item["run"] == "269":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-269.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-269.json",
            "REGISTRATION-269.md",
            "REPORT-269.json",
            "SHA256SUMS",
            "WeightedReserve.lean",
            "WeightedReserveAudit.lean",
            "docs/weighted-reserve-cost.md",
            "oracle269.py",
            "prompts/269-next-research-step.md",
            "solve269.py",
            "test_weight269.py",
        }, "Unexpected CP269 archive contents")
    if item["run"] == "268":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-268.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-268.json",
            "REGISTRATION-268.md",
            "REPORT-268.json",
            "ReservePlan.lean",
            "ReservePlanAudit.lean",
            "SHA256SUMS",
            "docs/active-reserve-switching.md",
            "oracle268.py",
            "prompts/268-next-research-step.md",
            "solve268.py",
            "test_reserve268.py",
        }, "Unexpected CP268 archive contents")
    if item["run"] == "267":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-267.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-267.json",
            "REGISTRATION-267.md",
            "REPORT-267.json",
            "SHA256SUMS",
            "SignalPlan.lean",
            "SignalPlanAudit.lean",
            "docs/partial-transfer-disclosure.md",
            "oracle267.py",
            "prompts/267-next-research-step.md",
            "solve267.py",
            "test_signal267.py",
        }, "Unexpected CP267 archive contents")
    if item["run"] == "266":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-266.md",
            "FixedPlan.lean",
            "FixedPlanAudit.lean",
            "LEAN-AUDIT.txt",
            "REGISTRATION-266.json",
            "REGISTRATION-266.md",
            "REPORT-266.json",
            "SHA256SUMS",
            "docs/fixed-transfer-portfolio.md",
            "oracle266.py",
            "prompts/266-next-research-step.md",
            "solve266.py",
            "test_commit266.py",
        }, "Unexpected CP266 archive contents")
    if item["run"] == "265":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-265.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-265.json",
            "REGISTRATION-265.md",
            "REPORT-265.json",
            "SHA256SUMS",
            "TransferCohort.lean",
            "TransferCohortAudit.lean",
            "docs/partial-band-transfer.md",
            "oracle265.py",
            "prompts/265-next-research-step.md",
            "solve265.py",
            "test_cohort265.py",
        }, "Unexpected CP265 archive contents")
    if item["run"] == "264":
        require({p.as_posix() for p in seen} == {
            "BandEdge.lean",
            "BandEdgeAudit.lean",
            "EXECUTION-264.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-264.json",
            "REGISTRATION-264.md",
            "REPORT-264.json",
            "SHA256SUMS",
            "docs/price-band-edge-sensitivity.md",
            "oracle264.py",
            "prompts/264-next-research-step.md",
            "solve264.py",
            "test_edge264.py",
        }, "Unexpected CP264 archive contents")
    if item["run"] == "263":
        require({p.as_posix() for p in seen} == {
            "ClauseCover.lean",
            "ClauseCoverAudit.lean",
            "EXECUTION-263.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-263.json",
            "REGISTRATION-263.md",
            "REPORT-263.json",
            "SHA256SUMS",
            "docs/menu-clause-certificates.md",
            "oracle263.py",
            "prompts/263-next-research-step.md",
            "solve263.py",
            "test_clause263.py",
        }, "Unexpected CP263 archive contents")
    if item["run"] == "262":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-262.md",
            "LEAN-AUDIT.txt",
            "PairOmit.lean",
            "PairOmitAudit.lean",
            "REGISTRATION-262.json",
            "REGISTRATION-262.md",
            "REPORT-262.json",
            "SHA256SUMS",
            "docs/paired-menu-omissions.md",
            "oracle262.py",
            "prompts/262-next-research-step.md",
            "solve262.py",
            "test_pair262.py",
        }, "Unexpected CP262 archive contents")
    if item["run"] == "261":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-261.md",
            "GroupOmit.lean",
            "GroupOmitAudit.lean",
            "LEAN-AUDIT.txt",
            "REGISTRATION-261.json",
            "REGISTRATION-261.md",
            "REPORT-261.json",
            "SHA256SUMS",
            "docs/correlated-menu-omissions.md",
            "oracle261.py",
            "prompts/261-next-research-step.md",
            "solve261.py",
            "test_group261.py",
        }, "Unexpected CP261 archive contents")
    if item["run"] == "260":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-260.md",
            "LEAN-AUDIT.txt",
            "MenuCapacity.lean",
            "MenuCapacityAudit.lean",
            "REGISTRATION-260.json",
            "REGISTRATION-260.md",
            "REPORT-260.json",
            "SHA256SUMS",
            "docs/menu-omission-capacity.md",
            "oracle260.py",
            "prompts/260-next-research-step.md",
            "solve260.py",
            "test_capacity260.py",
        }, "Unexpected CP260 archive contents")
    if item["run"] == "259":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-259.md",
            "LEAN-AUDIT.txt",
            "MenuSurvive.lean",
            "MenuSurviveAudit.lean",
            "REGISTRATION-259.json",
            "REGISTRATION-259.md",
            "REPORT-259.json",
            "SHA256SUMS",
            "docs/one-menu-removal.md",
            "oracle259.py",
            "prompts/259-next-research-step.md",
            "solve259.py",
            "test_survive259.py",
        }, "Unexpected CP259 archive contents")
    if item["run"] == "258":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-258.md",
            "LEAN-AUDIT.txt",
            "MenuCover.lean",
            "MenuCoverAudit.lean",
            "REGISTRATION-258.json",
            "REGISTRATION-258.md",
            "REPORT-258.json",
            "SHA256SUMS",
            "docs/minimum-outsider-portfolios.md",
            "oracle258.py",
            "prompts/258-next-research-step.md",
            "solve258.py",
            "test_cover258.py",
        }, "Unexpected CP258 archive contents")
    if item["run"] == "257":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-257.md",
            "LEAN-AUDIT.txt",
            "OutsiderMask.lean",
            "OutsiderMaskAudit.lean",
            "REGISTRATION-257.json",
            "REGISTRATION-257.md",
            "REPORT-257.json",
            "SHA256SUMS",
            "docs/outsider-menu-coverage.md",
            "oracle257.py",
            "prompts/257-next-research-step.md",
            "solve257.py",
            "test_outsider257.py",
        }, "Unexpected CP257 archive contents")
    if item["run"] == "256":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-256.md",
            "LEAN-AUDIT.txt",
            "MenuSupport.lean",
            "MenuSupportAudit.lean",
            "REGISTRATION-256.json",
            "REGISTRATION-256.md",
            "REPORT-256.json",
            "SHA256SUMS",
            "docs/expanded-menu-payment-support.md",
            "oracle256.py",
            "prompts/256-next-research-step.md",
            "solve256.py",
            "test_support256.py",
        }, "Unexpected CP256 archive contents")
    if item["run"] == "255":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-255.md",
            "LEAN-AUDIT.txt",
            "PaidThreshold.lean",
            "PaidThresholdAudit.lean",
            "REGISTRATION-255.json",
            "REGISTRATION-255.md",
            "REPORT-255.json",
            "SHA256SUMS",
            "docs/coarse-payment-signals.md",
            "oracle255.py",
            "prompts/255-next-research-step.md",
            "solve255.py",
            "test_threshold255.py",
        }, "Unexpected CP255 archive contents")
    if item["run"] == "254":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-254.md",
            "LEAN-AUDIT.txt",
            "PaidMix.lean",
            "PaidMixAudit.lean",
            "REGISTRATION-254.json",
            "REGISTRATION-254.md",
            "REPORT-254.json",
            "SHA256SUMS",
            "docs/unnamed-payment-composition.md",
            "oracle254.py",
            "prompts/254-next-research-step.md",
            "solve254.py",
            "test_mix254.py",
        }, "Unexpected CP254 archive contents")
    if item["run"] == "253":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-253.md",
            "LEAN-AUDIT.txt",
            "PaidCount.lean",
            "PaidCountAudit.lean",
            "REGISTRATION-253.json",
            "REGISTRATION-253.md",
            "REPORT-253.json",
            "SHA256SUMS",
            "docs/unnamed-payment-count.md",
            "oracle253.py",
            "prompts/253-next-research-step.md",
            "solve253.py",
            "test_count253.py",
        }, "Unexpected CP253 archive contents")
    if item["run"] == "252":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-252.md",
            "LEAN-AUDIT.txt",
            "PaidBuckets.lean",
            "PaidBucketsAudit.lean",
            "REGISTRATION-252.json",
            "REGISTRATION-252.md",
            "REPORT-252.json",
            "SHA256SUMS",
            "docs/joint-settlement-buckets.md",
            "oracle252.py",
            "prompts/252-next-research-step.md",
            "solve252.py",
            "test_paid252.py",
        }, "Unexpected CP252 archive contents")
    if item["run"] == "251":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-251.md",
            "GrantBucket.lean",
            "GrantBucketAudit.lean",
            "LEAN-AUDIT.txt",
            "REGISTRATION-251.json",
            "REGISTRATION-251.md",
            "REPORT-251.json",
            "SHA256SUMS",
            "docs/grant-scope-cash-buckets.md",
            "oracle251.py",
            "prompts/251-next-research-step.md",
            "solve251.py",
            "test_grant251.py",
        }, "Unexpected CP251 archive contents")
    if item["run"] == "250":
        require({p.as_posix() for p in seen} == {
            "CertQuote.lean",
            "CertQuoteAudit.lean",
            "EXECUTION-250.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-250.json",
            "REGISTRATION-250.md",
            "REPORT-250.json",
            "SHA256SUMS",
            "docs/certified-scheduled-quote.md",
            "oracle250.py",
            "prompts/250-next-research-step.md",
            "solve250.py",
            "test_cert250.py",
        }, "Unexpected CP250 archive contents")
    if item["run"] == "249":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-249.md",
            "LEAN-AUDIT.txt",
            "PairError.lean",
            "PairErrorAudit.lean",
            "REGISTRATION-249.json",
            "REGISTRATION-249.md",
            "REPORT-249.json",
            "SHA256SUMS",
            "docs/paired-quote-error.md",
            "oracle249.py",
            "prompts/249-next-research-step.md",
            "solve249.py",
            "test_pair249.py",
        }, "Unexpected CP249 archive contents")
    if item["run"] == "248":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-248.md",
            "LEAN-AUDIT.txt",
            "QuoteError.lean",
            "QuoteErrorAudit.lean",
            "REGISTRATION-248.json",
            "REGISTRATION-248.md",
            "REPORT-248.json",
            "SHA256SUMS",
            "docs/bounded-quote-error.md",
            "oracle248.py",
            "prompts/248-next-research-step.md",
            "solve248.py",
            "test_quote248.py",
        }, "Unexpected CP248 archive contents")
    if item["run"] == "247":
        require({p.as_posix() for p in seen} == {
            "CrossFields.lean",
            "CrossFieldsAudit.lean",
            "EXECUTION-247.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-247.json",
            "REGISTRATION-247.md",
            "REPORT-247.json",
            "SHA256SUMS",
            "docs/cross-field-disclosure.md",
            "oracle247.py",
            "prompts/247-next-research-step.md",
            "solve247.py",
            "test_cross247.py",
        }, "Unexpected CP247 archive contents")
    if item["run"] == "246":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-246.md",
            "LEAN-AUDIT.txt",
            "QuoteScope.lean",
            "QuoteScopeAudit.lean",
            "REGISTRATION-246.json",
            "REGISTRATION-246.md",
            "REPORT-246.json",
            "SHA256SUMS",
            "docs/partial-price-disclosure.md",
            "oracle246.py",
            "prompts/246-next-research-step.md",
            "solve246.py",
            "test_quote246.py",
        }, "Unexpected CP246 archive contents")
    if item["run"] == "245":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-245.md",
            "LEAN-AUDIT.txt",
            "MenuScope.lean",
            "MenuScopeAudit.lean",
            "REGISTRATION-245.json",
            "REGISTRATION-245.md",
            "REPORT-245.json",
            "SHA256SUMS",
            "docs/hidden-price-menu.md",
            "oracle245.py",
            "prompts/245-next-research-step.md",
            "solve245.py",
            "test_menu245.py",
        }, "Unexpected CP245 archive contents")
    if item["run"] == "244":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-244.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-244.json",
            "REGISTRATION-244.md",
            "REPORT-244.json",
            "RuleSet.lean",
            "RuleSetAudit.lean",
            "SHA256SUMS",
            "docs/three-rule-disclosure-budgets.md",
            "oracle244.py",
            "prompts/244-next-research-step.md",
            "solve244.py",
            "test_rules244.py",
        }, "Unexpected CP244 archive contents")
    if item["run"] == "243":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-243.md",
            "FailBudget.lean",
            "FailBudgetAudit.lean",
            "LEAN-AUDIT.txt",
            "REGISTRATION-243.json",
            "REGISTRATION-243.md",
            "REPORT-243.json",
            "SHA256SUMS",
            "docs/second-failure-stop.md",
            "oracle243.py",
            "prompts/243-next-research-step.md",
            "solve243.py",
            "test_fail243.py",
        }, "Unexpected CP243 archive contents")
    if item["run"] == "242":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-242.md",
            "LEAN-AUDIT.txt",
            "MixedMask.lean",
            "MixedMaskAudit.lean",
            "REGISTRATION-242.json",
            "REGISTRATION-242.md",
            "REPORT-242.json",
            "SHA256SUMS",
            "docs/mixed-report-field-budgets.md",
            "oracle242.py",
            "prompts/242-next-research-step.md",
            "solve242.py",
            "test_mixed242.py",
        }, "Unexpected CP242 archive contents")
    if item["run"] == "241":
        require({p.as_posix() for p in seen} == {
            "CashOmit.lean",
            "CashOmitAudit.lean",
            "EXECUTION-241.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-241.json",
            "REGISTRATION-241.md",
            "REPORT-241.json",
            "SHA256SUMS",
            "docs/missing-balance-fields.md",
            "oracle241.py",
            "prompts/241-next-research-step.md",
            "solve241.py",
            "test_cash241.py",
        }, "Unexpected CP241 archive contents")
    if item["run"] == "240":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-240.md",
            "FlagMask.lean",
            "FlagMaskAudit.lean",
            "LEAN-AUDIT.txt",
            "REGISTRATION-240.json",
            "REGISTRATION-240.md",
            "REPORT-240.json",
            "SHA256SUMS",
            "docs/attempt-presence-subsets.md",
            "oracle240.py",
            "prompts/240-next-research-step.md",
            "solve240.py",
            "test_flag240.py",
        }, "Unexpected CP240 archive contents")
    if item["run"] == "239":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-239.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-239.json",
            "REGISTRATION-239.md",
            "REPORT-239.json",
            "SHA256SUMS",
            "SkipStop.lean",
            "SkipStopAudit.lean",
            "docs/stop-or-skip.md",
            "oracle239.py",
            "prompts/239-next-research-step.md",
            "review239.py",
            "solve239.py",
            "test_skipstop239.py",
        }, "Unexpected CP239 archive contents")
    if item["run"] == "238":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-238.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-238.json",
            "REGISTRATION-238.md",
            "REPORT-238.json",
            "SHA256SUMS",
            "SettleObs.lean",
            "SettleObsAudit.lean",
            "docs/settlement-day-coverage.md",
            "oracle238.py",
            "prompts/238-next-research-step.md",
            "review238.py",
            "solve238.py",
            "test_settle238.py",
        }, "Unexpected CP238 archive contents")
    if item["run"] == "237":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-237.md",
            "LEAN-AUDIT.txt",
            "LatePay.lean",
            "LatePayAudit.lean",
            "REGISTRATION-237.json",
            "REGISTRATION-237.md",
            "REPORT-237.json",
            "SHA256SUMS",
            "docs/delayed-first-payment.md",
            "oracle237.py",
            "prompts/237-next-research-step.md",
            "review237.py",
            "solve237.py",
            "test_late237.py",
        }, "Unexpected CP237 archive contents")
    if item["run"] == "236":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-236.md",
            "LEAN-AUDIT.txt",
            "ObsLat.lean",
            "ObsLatAudit.lean",
            "REGISTRATION-236.json",
            "REGISTRATION-236.md",
            "REPORT-236.json",
            "SHA256SUMS",
            "docs/payment-observation-lattice.md",
            "oracle236.py",
            "prompts/236-next-research-step.md",
            "review236.py",
            "solve236.py",
            "test_lattice236.py",
        }, "Unexpected CP236 archive contents")
    if item["run"] == "235":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-235.md",
            "LEAN-AUDIT.txt",
            "OneObs.lean",
            "OneObsAudit.lean",
            "REGISTRATION-235.json",
            "REGISTRATION-235.md",
            "REPORT-235.json",
            "SHA256SUMS",
            "docs/single-payment-observation.md",
            "oracle235.py",
            "prompts/235-next-research-step.md",
            "review235.py",
            "solve235.py",
            "test_oneobs235.py",
        }, "Unexpected CP235 archive contents")
    if item["run"] == "234":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-234.md",
            "LEAN-AUDIT.txt",
            "PayObs.lean",
            "PayObsAudit.lean",
            "REGISTRATION-234.json",
            "REGISTRATION-234.md",
            "REPORT-234.json",
            "SHA256SUMS",
            "docs/payment-report-identification.md",
            "oracle234.py",
            "prompts/234-next-research-step.md",
            "review234.py",
            "solve234.py",
            "test_payobs234.py",
        }, "Unexpected CP234 archive contents")
    if item["run"] == "233":
        require({p.as_posix() for p in seen} == {
            "ArrearsOrder.lean",
            "ArrearsOrderAudit.lean",
            "EXECUTION-233.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-233.json",
            "REGISTRATION-233.md",
            "REPORT-233.json",
            "SHA256SUMS",
            "SOURCE-233.json",
            "docs/arrears-order-identification.md",
            "oracle233.py",
            "project233.py",
            "prompts/233-next-research-step.md",
            "review233.py",
            "solve233.py",
            "test_arrears233.py",
        }, "Unexpected CP233 archive contents")
    if item["run"] == "232":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-232.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-232.json",
            "REGISTRATION-232.md",
            "REPORT-232.json",
            "SHA256SUMS",
            "WeightCut.lean",
            "WeightCutAudit.lean",
            "docs/purpose-weight-thresholds.md",
            "oracle232.py",
            "prompts/232-next-research-step.md",
            "review232.py",
            "solve232.py",
            "test_weight232.py",
        }, "Unexpected CP232 archive contents")
    if item["run"] == "231":
        require({p.as_posix() for p in seen} == {
            "BundleCash.lean",
            "BundleCashAudit.lean",
            "EXECUTION-231.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-231.json",
            "REGISTRATION-231.md",
            "REPORT-231.json",
            "SHA256SUMS",
            "docs/three-claim-bundles.md",
            "oracle231.py",
            "parent229.py",
            "parent230.py",
            "prompts/231-next-research-step.md",
            "review231.py",
            "solve231.py",
            "test_bundle231.py",
        }, "Unexpected CP231 archive contents")
    if item["run"] == "230":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-230.md",
            "LEAN-AUDIT.txt",
            "OrderCash.lean",
            "OrderCashAudit.lean",
            "REGISTRATION-230.json",
            "REGISTRATION-230.md",
            "REPORT-230.json",
            "SHA256SUMS",
            "docs/matched-cash-payment-order.md",
            "oracle230.py",
            "parent229.py",
            "prompts/230-next-research-step.md",
            "review230.py",
            "solve230.py",
            "test_order230.py",
        }, "Unexpected CP230 archive contents")
    if item["run"] == "229":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-229.md",
            "LEAN-AUDIT.txt",
            "PrefixCash.lean",
            "PrefixCashAudit.lean",
            "REGISTRATION-229.json",
            "REGISTRATION-229.md",
            "REPORT-229.json",
            "SHA256SUMS",
            "docs/prefix-cash-ledger.md",
            "oracle229.py",
            "prompts/229-next-research-step.md",
            "review229.py",
            "solve229.py",
            "test_prefix229.py",
        }, "Unexpected CP229 archive contents")
    if item["run"] == "228":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-228.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-228.json",
            "REGISTRATION-228.md",
            "REPORT-228.json",
            "SHA256SUMS",
            "ThreeClock.lean",
            "ThreeClockAudit.lean",
            "docs/payment-clock-admission.md",
            "oracle228.py",
            "prompts/228-next-research-step.md",
            "review228.py",
            "solve228.py",
            "test_clock228.py",
        }, "Unexpected CP228 archive contents")
    if item["run"] == "227":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-227.md",
            "LEAN-AUDIT.txt",
            "SOURCE-227.json",
            "PublicDate.lean",
            "PublicDateAudit.lean",
            "REGISTRATION-227.json",
            "REGISTRATION-227.md",
            "REPORT-227.json",
            "SHA256SUMS",
            "docs/public-payment-asof.md",
            "prompts/227-next-research-step.md",
            "review227.py",
            "solve227.py",
            "test_public_date227.py",
        }, "Unexpected CP227 archive contents")
    if item["run"] == "226":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-226.md",
            "LEAN-AUDIT.txt",
            "MODEL-226.json",
            "SwitchLine.lean",
            "SwitchLineAudit.lean",
            "REGISTRATION-226.json",
            "REGISTRATION-226.md",
            "REPORT-226.json",
            "SHA256SUMS",
            "docs/strict-material-switch-line.md",
            "oracle226.py",
            "prompts/226-next-research-step.md",
            "review226.py",
            "solve226.py",
            "test_switch_line226.py",
        }, "Unexpected CP226 archive contents")
    if item["run"] == "225":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-225.md",
            "LEAN-AUDIT.txt",
            "MODEL-225.json",
            "SwitchLabels.lean",
            "SwitchLabelsAudit.lean",
            "REGISTRATION-225.json",
            "REGISTRATION-225.md",
            "REPORT-225.json",
            "SHA256SUMS",
            "docs/occasional-verification-disclosure.md",
            "oracle225.py",
            "prompts/225-next-research-step.md",
            "review225.py",
            "solve225.py",
            "test_switch_labels225.py",
        }, "Unexpected CP225 archive contents")
    if item["run"] == "224":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-224.md",
            "LEAN-AUDIT.txt",
            "MODEL-224.json",
            "LabelTransport.lean",
            "LabelTransportAudit.lean",
            "REGISTRATION-224.json",
            "REGISTRATION-224.md",
            "REPORT-224.json",
            "SHA256SUMS",
            "docs/anonymous-verification-labels.md",
            "oracle224.py",
            "prompts/224-next-research-step.md",
            "review224.py",
            "solve224.py",
            "test_label_transport224.py",
        }, "Unexpected CP224 archive contents")
    if item["run"] == "223":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-223.md",
            "LEAN-AUDIT.txt",
            "MODEL-223.json",
            "ObserveCash.lean",
            "ObserveCashAudit.lean",
            "REGISTRATION-223.json",
            "REGISTRATION-223.md",
            "REPORT-223.json",
            "SHA256SUMS",
            "docs/verification-eligibility-disclosure.md",
            "oracle223.py",
            "prompts/223-next-research-step.md",
            "review223.py",
            "solve223.py",
            "test_observe_cash223.py",
        }, "Unexpected CP223 archive contents")
    if item["run"] == "222":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-222.md",
            "LEAN-AUDIT.txt",
            "MODEL-222.json",
            "ReleaseCash.lean",
            "ReleaseCashAudit.lean",
            "REGISTRATION-222.json",
            "REGISTRATION-222.md",
            "REPORT-222.json",
            "SHA256SUMS",
            "docs/award-conditioned-release.md",
            "oracle222.py",
            "prompts/222-next-research-step.md",
            "review222.py",
            "solve222.py",
            "test_release_cash222.py",
        }, "Unexpected CP222 archive contents")
    if item["run"] == "221":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-221.md",
            "LEAN-AUDIT.txt",
            "MODEL-221.json",
            "SeatCash.lean",
            "SeatCashAudit.lean",
            "REGISTRATION-221.json",
            "REGISTRATION-221.md",
            "REPORT-221.json",
            "SHA256SUMS",
            "docs/seat-confirmation-cash.md",
            "oracle221.py",
            "prompts/221-next-research-step.md",
            "review221.py",
            "solve221.py",
            "test_seat_cash221.py",
        }, "Unexpected CP221 archive contents")
    if item["run"] == "220":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-220.md",
            "LEAN-AUDIT.txt",
            "MODEL-220.json",
            "CashRegion.lean",
            "CashRegionAudit.lean",
            "REGISTRATION-220.json",
            "REGISTRATION-220.md",
            "REPORT-220.json",
            "SHA256SUMS",
            "docs/confirmation-cash-region.md",
            "oracle220.py",
            "prompts/220-next-research-step.md",
            "review220.py",
            "solve220.py",
            "test_cash_region220.py",
        }, "Unexpected CP220 archive contents")
    if item["run"] == "219":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-219.md",
            "LEAN-AUDIT.txt",
            "MODEL-219.json",
            "OwnerWallet.lean",
            "OwnerWalletAudit.lean",
            "REGISTRATION-219.json",
            "REGISTRATION-219.md",
            "REPORT-219.json",
            "SHA256SUMS",
            "docs/owner-verification-wallet.md",
            "oracle219.py",
            "prompts/219-next-research-step.md",
            "review219.py",
            "solve219.py",
            "test_owner_wallet219.py",
        }, "Unexpected CP219 archive contents")
    if item["run"] == "218":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-218.md",
            "LEAN-AUDIT.txt",
            "MODEL-218.json",
            "REGISTRATION-218.json",
            "REGISTRATION-218.md",
            "REPORT-218.json",
            "SHA256SUMS",
            "TollLine.lean",
            "TollLineAudit.lean",
            "docs/voluntary-confirmation-toll-line.md",
            "oracle218.py",
            "prompts/218-next-research-step.md",
            "review218.py",
            "solve218.py",
            "test_toll_line218.py",
        }, "Unexpected CP218 archive contents")
    if item["run"] == "217":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-217.md",
            "LEAN-AUDIT.txt",
            "MODEL-217.json",
            "REGISTRATION-217.json",
            "REGISTRATION-217.md",
            "REPORT-217.json",
            "SHA256SUMS",
            "VerifyToll.lean",
            "VerifyTollAudit.lean",
            "docs/voluntary-public-confirmation.md",
            "oracle217.py",
            "prompts/217-next-research-step.md",
            "review217.py",
            "solve217.py",
            "test_verify_toll217.py",
        }, "Unexpected CP217 archive contents")
    if item["run"] == "216":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-216.md",
            "LEAN-AUDIT.txt",
            "MODEL-216.json",
            "PartialConfirm.lean",
            "PartialConfirmAudit.lean",
            "REGISTRATION-216.json",
            "REGISTRATION-216.md",
            "REPORT-216.json",
            "SHA256SUMS",
            "docs/partial-blank-confirmation-line.md",
            "oracle216.py",
            "prompts/216-next-research-step.md",
            "review216.py",
            "solve216.py",
            "test_partial_confirm216.py",
        }, "Unexpected CP216 archive contents")
    if item["run"] == "215":
        require({p.as_posix() for p in seen} == {
            "BlankConfirm.lean",
            "BlankConfirmAudit.lean",
            "EXECUTION-215.md",
            "LEAN-AUDIT.txt",
            "MODEL-215.json",
            "REGISTRATION-215.json",
            "REGISTRATION-215.md",
            "REPORT-215.json",
            "SHA256SUMS",
            "docs/blank-confirmation.md",
            "oracle215.py",
            "prompts/215-next-research-step.md",
            "review215.py",
            "solve215.py",
            "test_blank_confirm215.py",
        }, "Unexpected CP215 archive contents")
    if item["run"] == "214":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-214.md",
            "LEAN-AUDIT.txt",
            "MODEL-214.json",
            "REGISTRATION-214.json",
            "REGISTRATION-214.md",
            "REPORT-214.json",
            "SHA256SUMS",
            "SilenceLine.lean",
            "SilenceLineAudit.lean",
            "docs/informative-silence-line.md",
            "oracle214.py",
            "prompts/214-next-research-step.md",
            "review214.py",
            "solve214.py",
            "test_silence_line214.py",
        }, "Unexpected CP214 archive contents")
    if item["run"] == "213":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-213.md",
            "LEAN-AUDIT.txt",
            "MODEL-213.json",
            "MissingNotice.lean",
            "MissingNoticeAudit.lean",
            "REGISTRATION-213.json",
            "REGISTRATION-213.md",
            "REPORT-213.json",
            "SHA256SUMS",
            "docs/missing-funding-notice.md",
            "oracle213.py",
            "prompts/213-next-research-step.md",
            "review213.py",
            "solve213.py",
            "test_missing_notice213.py",
        }, "Unexpected CP213 archive contents")
    if item["run"] == "212":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-212.md",
            "ErrorMixLine.lean",
            "ErrorMixLineAudit.lean",
            "LEAN-AUDIT.txt",
            "MODEL-212.json",
            "REGISTRATION-212.json",
            "REGISTRATION-212.md",
            "REPORT-212.json",
            "SHA256SUMS",
            "docs/funding-notice-error-mix-line.md",
            "oracle212.py",
            "prompts/212-next-research-step.md",
            "review212.py",
            "solve212.py",
            "test_error_mix212.py",
        }, "Unexpected CP212 archive contents")
    if item["run"] == "211":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-211.md",
            "LEAN-AUDIT.txt",
            "MODEL-211.json",
            "NoticeErrors.lean",
            "NoticeErrorsAudit.lean",
            "REGISTRATION-211.json",
            "REGISTRATION-211.md",
            "REPORT-211.json",
            "SHA256SUMS",
            "docs/asymmetric-funding-notice.md",
            "oracle211.py",
            "prompts/211-next-research-step.md",
            "review211.py",
            "solve211.py",
            "test_notice_errors211.py",
        }, "Unexpected CP211 archive contents")
    if item["run"] == "210":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-210.md",
            "LEAN-AUDIT.txt",
            "MODEL-210.json",
            "NoticeAccuracy.lean",
            "NoticeAccuracyAudit.lean",
            "REGISTRATION-210.json",
            "REGISTRATION-210.md",
            "REPORT-210.json",
            "SHA256SUMS",
            "docs/funding-notice-accuracy-line.md",
            "oracle210.py",
            "prompts/210-next-research-step.md",
            "review210.py",
            "solve210.py",
            "test_notice_accuracy210.py",
        }, "Unexpected CP210 archive contents")
    if item["run"] == "209":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-209.md",
            "FundingNotice.lean",
            "FundingNoticeAudit.lean",
            "LEAN-AUDIT.txt",
            "MODEL-209.json",
            "REGISTRATION-209.json",
            "REGISTRATION-209.md",
            "REPORT-209.json",
            "SHA256SUMS",
            "docs/noisy-funding-notice.md",
            "oracle209.py",
            "prompts/209-next-research-step.md",
            "review209.py",
            "solve209.py",
            "test_funding_notice209.py",
        }, "Unexpected CP209 archive contents")
    if item["run"] == "208":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-208.md",
            "GrantDisclosure.lean",
            "GrantDisclosureAudit.lean",
            "LEAN-AUDIT.txt",
            "MODEL-208.json",
            "REGISTRATION-208.json",
            "REGISTRATION-208.md",
            "REPORT-208.json",
            "SHA256SUMS",
            "docs/grant-disclosure.md",
            "oracle208.py",
            "prompts/208-next-research-step.md",
            "review208.py",
            "solve208.py",
            "test_grant_disclosure208.py",
        }, "Unexpected CP208 archive contents")
    if item["run"] == "207":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-207.md",
            "GrantFeeTriangle.lean",
            "GrantFeeTriangleAudit.lean",
            "LEAN-AUDIT.txt",
            "MODEL-207.json",
            "REGISTRATION-207.json",
            "REGISTRATION-207.md",
            "REPORT-207.json",
            "SHA256SUMS",
            "anchors207.py",
            "docs/grant-fee-triangle.md",
            "oracle207.py",
            "prompts/207-next-research-step.md",
            "review207.py",
            "solve207.py",
            "test_grant_fee_triangle207.py",
        }, "Unexpected CP207 archive contents")
    if item["run"] == "206":
        require({p.as_posix() for p in seen} == {
            "CashOneFeeLine.lean",
            "CashOneFeeLineAudit.lean",
            "EXECUTION-206.md",
            "LEAN-AUDIT.txt",
            "MODEL-206.json",
            "REGISTRATION-206.json",
            "REGISTRATION-206.md",
            "REPORT-206.json",
            "SHA256SUMS",
            "docs/cash-one-fee-line.md",
            "oracle206.py",
            "physical206.py",
            "prompts/206-next-research-step.md",
            "review206.py",
            "solve206.py",
            "test_cash_one_fee206.py",
        }, "Unexpected CP206 archive contents")
    if item["run"] == "205":
        require({p.as_posix() for p in seen} == {
            "CashOneRefusal.lean",
            "CashOneRefusalAudit.lean",
            "EXECUTION-205.md",
            "LEAN-AUDIT.txt",
            "MODEL-205.json",
            "REGISTRATION-205.json",
            "REGISTRATION-205.md",
            "REPORT-205.json",
            "SHA256SUMS",
            "docs/cash-one-refusal.md",
            "oracle205.py",
            "prompts/205-next-research-step.md",
            "review205.py",
            "solve205.py",
            "test_cash_one_refusal205.py",
        }, "Unexpected CP205 archive contents")
    if item["run"] == "204":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-204.md",
            "GrantProbabilityLine.lean",
            "GrantProbabilityLineAudit.lean",
            "LEAN-AUDIT.txt",
            "MODEL-204.json",
            "REGISTRATION-204.json",
            "REGISTRATION-204.md",
            "REPORT-204.json",
            "SHA256SUMS",
            "docs/grant-probability-line.md",
            "oracle204.py",
            "physical204.py",
            "prompts/204-next-research-step.md",
            "review204.py",
            "solve204.py",
            "test_grant_line204.py",
        }, "Unexpected CP204 archive contents")
    if item["run"] == "203":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-203.md",
            "GrantUpstream.lean",
            "GrantUpstreamAudit.lean",
            "LEAN-AUDIT.txt",
            "MODEL-203.json",
            "REGISTRATION-203.json",
            "REGISTRATION-203.md",
            "REPORT-203.json",
            "SHA256SUMS",
            "docs/grant-upstream-support.md",
            "oracle203.py",
            "prompts/203-next-research-step.md",
            "review203.py",
            "solve203.py",
            "test_grant_upstream203.py",
        }, "Unexpected CP203 archive contents")
    if item["run"] == "202":
        require({p.as_posix() for p in seen} == {
            "BuyerBudgetSupport.lean",
            "BuyerBudgetSupportAudit.lean",
            "EXECUTION-202.md",
            "LEAN-AUDIT.txt",
            "MODEL-202.json",
            "REGISTRATION-202.json",
            "REGISTRATION-202.md",
            "REPORT-202.json",
            "SHA256SUMS",
            "docs/buyer-budget-pure-support.md",
            "oracle202.py",
            "prompts/202-next-research-step.md",
            "review202.py",
            "solve202.py",
            "test_budget_support202.py",
        }, "Unexpected CP202 archive contents")
    if item["run"] == "201":
        require({p.as_posix() for p in seen} == {
            "BuyerCashCarry.lean",
            "BuyerCashCarryAudit.lean",
            "EXECUTION-201.md",
            "LEAN-AUDIT.txt",
            "MODEL-201.json",
            "REGISTRATION-201.json",
            "REGISTRATION-201.md",
            "REPORT-201.json",
            "SHA256SUMS",
            "cover201.py",
            "docs/buyer-cash-carry.md",
            "oracle201.py",
            "prompts/201-next-research-step.md",
            "replay201.py",
            "review201.py",
            "test_buyer_carry201.py",
        }, "Unexpected CP201 archive contents")
    if item["run"] == "200":
        require({p.as_posix() for p in seen} == {
            "BuyerReserveGate.lean",
            "BuyerReserveGateAudit.lean",
            "EXECUTION-200.md",
            "LEAN-AUDIT.txt",
            "MODEL-200.json",
            "REGISTRATION-200.json",
            "REGISTRATION-200.md",
            "REPORT-200.json",
            "SHA256SUMS",
            "docs/buyer-reserve-funding.md",
            "oracle200.py",
            "prompts/200-next-research-step.md",
            "review200.py",
            "solve200.py",
            "test_buyer_reserve200.py",
        }, "Unexpected CP200 archive contents")
    if item["run"] == "199":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-199.md",
            "LEAN-AUDIT.txt",
            "MODEL-199.json",
            "REGISTRATION-199.json",
            "REGISTRATION-199.md",
            "REPORT-199.json",
            "ReceiptFunding.lean",
            "ReceiptFundingAudit.lean",
            "SHA256SUMS",
            "docs/receipt-conditioned-funding.md",
            "oracle199.py",
            "prompts/199-next-research-step.md",
            "review199.py",
            "solve199.py",
            "test_receipt_funding199.py",
        }, "Unexpected CP199 archive contents")
    if item["run"] == "198":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-198.md",
            "JointFeeFundingEarly.lean",
            "JointFeeFundingEarlyAudit.lean",
            "LEAN-AUDIT.txt",
            "MODEL-198.json",
            "PREFLIGHT-198.json",
            "REGISTRATION-198.json",
            "REPORT-198.json",
            "SHA256SUMS",
            "docs/joint-fee-funding-early-prices.md",
            "oracle198.py",
            "prompts/198-next-research-step.md",
            "review198.py",
            "solve198.py",
            "test_joint_early198.py",
        }, "Unexpected CP198 archive contents")
    if item["run"] == "197":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-197.md",
            "FundingFeeArrangement.lean",
            "FundingFeeArrangementAudit.lean",
            "LEAN-AUDIT.txt",
            "MODEL-197.json",
            "PREFLIGHT-197.json",
            "REGISTRATION-197.json",
            "REPORT-197.json",
            "SHA256SUMS",
            "docs/joint-fee-funding-arrangement.md",
            "geometry197.py",
            "model197.py",
            "oracle197.py",
            "prompts/197-next-research-step.md",
            "review197.py",
            "test_funding_fee197.py",
        }, "Unexpected CP197 archive contents")
    if item["run"] == "196":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-196.md",
            "FundingLine.lean",
            "FundingLineAudit.lean",
            "LEAN-AUDIT.txt",
            "MODEL-196.json",
            "REGISTRATION-196.json",
            "REPORT-196.json",
            "SHA256SUMS",
            "docs/continuous-fixed-fee-funding.md",
            "oracle196.py",
            "prompts/196-next-research-step.md",
            "review196.py",
            "solve196.py",
            "test_funding_line196.py",
        }, "Unexpected CP196 archive contents")
    if item["run"] == "195":
        require({p.as_posix() for p in seen} == {
            "DryFeeEdge.lean",
            "DryFeeEdgeAudit.lean",
            "EXECUTION-195.md",
            "LEAN-AUDIT.txt",
            "MODEL-195.json",
            "REGISTRATION-195.json",
            "REPORT-195.json",
            "SHA256SUMS",
            "docs/continuous-dry-fee-edge.md",
            "oracle195.py",
            "prompts/195-next-research-step.md",
            "review195.py",
            "solve195.py",
            "test_dry_fee_edge195.py",
        }, "Unexpected CP195 archive contents")
    if item["run"] == "194":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-194.md",
            "EarlyQuoteSupport.lean",
            "EarlyQuoteSupportAudit.lean",
            "LEAN-AUDIT.txt",
            "OUTCOMES-194.json",
            "REGISTRATION-194.json",
            "REPORT-194.json",
            "SHA256SUMS",
            "docs/symmetric-early-price-support.md",
            "oracle194.py",
            "prompts/194-next-research-step.md",
            "review194.py",
            "solve194.py",
            "test_early_quote_support194.py",
        }, "Unexpected CP194 archive contents")
    if item["run"] == "193":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-193.md",
            "IntermediatePureSupport.lean",
            "IntermediatePureSupportAudit.lean",
            "L-BANK-193.json",
            "LEAN-AUDIT.txt",
            "REGISTRATION-193.json",
            "REPORT-193.json",
            "SHA256SUMS",
            "docs/intermediate-wait-and-exit-support.md",
            "oracle193.py",
            "prompts/193-next-research-step.md",
            "review193.py",
            "solve193.py",
            "test_intermediate_support193.py",
        }, "Unexpected CP193 archive contents")
    if item["run"] == "192":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-192.md",
            "LEAN-AUDIT.txt",
            "REGISTRATION-192.json",
            "REPORT-192.json",
            "SHA256SUMS",
            "SUPPORT-192.json",
            "TerminalPureSupport.lean",
            "TerminalPureSupportAudit.lean",
            "docs/final-bid-and-retirement-support.md",
            "literal192.py",
            "oracle192.py",
            "prompts/192-next-research-step.md",
            "review192.py",
            "solve192.py",
            "test_terminal_support192.py",
        }, "Unexpected CP192 archive contents")
    if item["run"] == "191":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-191.md", "LEAN-AUDIT.txt", "REGISTRATION-191.json",
            "REPORT-191.json", "ReducedTerminalBank.lean", "ReducedTerminalBankAudit.lean",
            "SHA256SUMS", "bank191.py", "docs/reduced-terminal-bank.md",
            "oracle191.py", "prompts/191-next-research-step.md", "reconcile191.py",
            "test_terminal_bank191.py",
        }, "Unexpected CP191 archive contents")
    if item["run"] == "190":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-190.md", "LEAN-AUDIT.txt", "NATIVE-190.json",
            "ORACLE-190.json", "RECONCILE-190.json", "REGISTRATION-190.json",
            "SHA256SUMS", "SuffixState.lean", "SuffixStateAudit.lean",
            "docs/terminal-replay-equivalence.md", "oracle190.py", "prompts/190-next-research-step.md",
            "reconcile190.py", "replay190.py", "test_suffix190.py",
        }, "Unexpected CP190 archive contents")
    if item["run"] == "189":
        require({p.as_posix() for p in seen} == {
            "COVER-189.json", "EXECUTION-189.md", "LEAN-AUDIT.txt",
            "ORACLE-189.json", "REGISTRATION-189.json", "SHA256SUMS",
            "WitnessCover.lean", "WitnessCoverAudit.lean", "cover189.py",
            "docs/prefix-preserving-witness-cover.md", "oracle189.py", "prompts/189-next-research-step.md",
            "test_cover189.py",
        }, "Unexpected CP189 archive contents")
    if item["run"] == "188":
        require({p.as_posix() for p in seen} == {
            "EXECUTION-188.md", "LEAN-AUDIT.txt", "RECONCILE-188.json",
            "REGISTRATION-188.json", "SHA256SUMS", "SymmetricQuoteCensus.lean",
            "SymmetricQuoteCensusAudit.lean", "direct188.py", "docs/symmetric-early-quote-census.md",
            "native188.py", "prompts/188-next-research-step.md", "reconcile188.py",
            "test_quote_census188.py",
        }, "Unexpected CP188 archive contents")
    if item["run"] == "187":
        require({p.as_posix() for p in seen} == {
            "ContinuousMiddleWait.lean", "ContinuousMiddleWaitAudit.lean", "EXECUTION-187.md",
            "LEAN-AUDIT.txt", "POLYGON-187.json", "RECONCILE-187.json",
            "REGISTRATION-187.json", "REPORT-187.json", "SHA256SUMS",
            "TRACE-187.json", "bank187.py", "docs/continuous-middle-seller-voluntary-entry.md",
            "polygon187.py", "prompts/187-next-research-step.md", "reconcile187.py",
            "solve187.py", "test_continuous187.py",
        }, "Unexpected CP187 archive contents")
    if item["run"] == "009":
        require({p.as_posix() for p in seen} == {"README.txt", "CP009-matched-verification.patch"},
                "Unexpected CP009 archive contents")
        return
    pinned = {}
    manifest = dst / "SHA256SUMS"
    for line in manifest.read_text().splitlines():
        m = re.fullmatch(r"([0-9a-f]{64})  ([A-Za-z0-9_./-]+)", line)
        require(m is not None, f"Bad manifest line in {name}")
        checksum, relative = m.groups()
        p = PurePosixPath(relative)
        require(p in seen and not p.is_absolute() and ".." not in p.parts and relative not in pinned,
                f"Unsafe or repeated manifest path: {relative}")
        pinned[relative] = checksum
    actual = {p.relative_to(dst).as_posix() for p in dst.rglob("*")
              if p.is_file() and p != manifest}
    require(set(pinned) == actual, f"Incomplete payload manifest: {name}")
    for relative, expected in pinned.items():
        require(sha((dst / relative).read_bytes()) == expected, f"Payload mismatch: {name}/{relative}")
    prompt = dst / item["prompt_member"]
    require(prompt.read_bytes() == (ROOT / "prompts" / prompt.name).read_bytes(), f"Prompt drift: {name}")



EXTENSION_TAIL = ("307", "308", "309")
EXTENSION_FILES = {
    "307": ("one-offset-repair", "test_extension307.py"),
    "308": ("two-offset-repair", "test_pair308.py"),
    "309": ("priced-offset-repair", "test_price309.py"),
}


def extension_member_tests(n, dst, env):
    slug, focus = EXTENSION_FILES[n]
    doc = f"docs/{slug}.md"
    require((dst/doc).read_bytes() == (ROOT/doc).read_bytes(), f"CP{n} result document drift")
    require((dst/f"REGISTRATION-{n}.json").read_bytes() ==
            (ROOT/f"configs/{slug}.json").read_bytes(), f"CP{n} registration drift")
    run([PY, f"test_oracle{n}.py"], dst, env)
    run([PY, focus], dst, env)
    tests = run([PY, "-m", "unittest", "-v"], dst, env)
    count = re.search(rb"Ran [0-9]+ tests?", tests)
    require(count is not None, f"CP{n} missing test census")
    return count[0].decode()


def extension_replay(n, dst, env):
    replay = run([PY, f"solve{n}.py", str(ROOT)], dst, env, timeout=300)
    require(replay == (dst/f"REPORT-{n}.json").read_bytes(), f"CP{n} extension observations drift")


PROTECTED_CHAIN = ("310", "311", "312", "313", "314", "315", "316", "317", "318", "319", "320", "321", "322")
PROTECTED_FILES = {
    "310": ("protected-offset-repair", "test_protect310.py"),
    "311": ("offset-loss-allowance", "test_allow311.py"),
    "312": ("subgroup-loss-guard", "test_local312.py"),
    "313": ("two-pair-loss-lottery", "test_mix313.py"),
    "314": ("chance-capped-lottery", "test_chance314.py"),
    "315": ("sparse-price-certificates", "test_prices315.py"),
    "316": ("optimal-lottery-stability", "test_gap316.py"),
    "317": ("sharp-outside-mass", "test_signed317.py"),
    "318": ("continuous-tolerance-curve", "test_blend318.py"),
    "319": ("equal-expected-spend", "test_spend319.py"),
    "320": ("exact-equal-spend", "test_spend320.py"),
    "321": ("spend-departure-frontier", "test_frontier321.py"),
    "322": ("single-loss-cap-relief", "test_relief322.py"),
}


def protected_member_tests(n, dst, env):
    slug, focus = PROTECTED_FILES[n]
    doc = f"docs/{slug}.md"
    require((dst/doc).read_bytes() == (ROOT/doc).read_bytes(), f"CP{n} result document drift")
    require((dst/f"REGISTRATION-{n}.json").read_bytes() ==
            (ROOT/f"configs/{slug}.json").read_bytes(), f"CP{n} registration drift")
    run([PY, f"test_oracle{n}.py"], dst, env)
    tests = run([PY, focus], dst, env)
    count = re.search(rb"Ran [0-9]+ tests?", tests)
    require(count is not None, f"CP{n} missing test census")
    return count[0].decode()


def extension_chain(work, selected, runs=EXTENSION_TAIL, member_tests=None):
    """The last solver fully replays and byte-compares every linked ancestor.

    Check each archive pin, extraction, independent and focused tests.
    A single timeout bounds the entire nested computation; no success is
    printed before the root solver (including ancestor checks) passes.
    """
    require(tuple(item["run"] for item in selected) == runs,
            "Unexpected nested extension archive roster")
    if member_tests is None:
        member_tests = extension_member_tests
    env = os.environ | {"PYTHONPATH": str(ROOT)}
    roots = {}
    counts = {}
    for item in selected:
        n = item["run"]
        dst = work / n
        dst.mkdir()
        unpack(item, dst)
        roots[n] = dst
        counts[n] = member_tests(n, dst, env)
    for lower, upper in zip(runs, runs[1:]):
        old = selected[runs.index(lower)]
        receipt = json.loads((roots[upper]/f"REGISTRATION-{upper}.json").read_bytes())
        require(receipt["parent_digest"] == old["sha256"] and
                receipt["parent_report"] == sha((roots[lower]/f"REPORT-{lower}.json").read_bytes()),
                f"CP{upper} nested extension no longer binds CP{lower}")
    latest = runs[-1]
    extension_replay(latest, roots[latest], env)
    for n in runs:
        print(f"CP{n}: {counts[n]}, independent replay passed", flush=True)


def python_checks(n, dst):
    env = os.environ | {"PYTHONPATH": str(ROOT)}
    if n in PROTECTED_FILES:
        count = protected_member_tests(n, dst, env)
        extension_replay(n, dst, env)
        print(f"CP{n}: {count}, independent replay passed", flush=True)
        return
    elif n in EXTENSION_FILES:
        count = extension_member_tests(n, dst, env)
        extension_replay(n, dst, env)
        print(f"CP{n}: {count}, independent replay passed", flush=True)
        return
    elif n == "306":
        name = "docs/budget-misses.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP306 result document drift")
        require((dst/"REGISTRATION-306.json").read_bytes() ==
                (ROOT/"configs/budget-misses.json").read_bytes(), "CP306 registration drift")
        run([PY, "test_oracle306.py"], dst, env)
        run([PY, "test_budget306.py"], dst, env)
        replay = run([PY, "solve306.py", str(ROOT)], dst, env, timeout=300)
        require(replay == (dst/"REPORT-306.json").read_bytes(), "CP306 budget-misses observations drift")
    elif n == "305":
        name = "docs/structure-transfer.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP305 result document drift")
        require((dst/"REGISTRATION-305.json").read_bytes() ==
                (ROOT/"configs/structure-transfer.json").read_bytes(), "CP305 registration drift")
        run([PY, "test_oracle305.py"], dst, env)
        run([PY, "test_transfer305.py"], dst, env)
        replay = run([PY, "solve305.py", str(ROOT)], dst, env, timeout=300)
        require(replay == (dst/"REPORT-305.json").read_bytes(), "CP305 structure-transfer observations drift")
    elif n == "304":
        name = "docs/sparse-library.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP304 result document drift")
        require((dst/"REGISTRATION-304.json").read_bytes() ==
                (ROOT/"configs/sparse-library.json").read_bytes(), "CP304 registration drift")
        run([PY, "test_oracle304.py"], dst, env)
        run([PY, "test_library304.py"], dst, env)
        replay = run([PY, "solve304.py", str(ROOT)], dst, env, timeout=300)
        require(replay == (dst/"REPORT-304.json").read_bytes(), "CP304 sparse-library observations drift")
    elif n == "303":
        name = "docs/placement-cover.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP303 result document drift")
        require((dst/"REGISTRATION-303.json").read_bytes() ==
                (ROOT/"configs/placement-cover.json").read_bytes(), "CP303 registration drift")
        run([PY, "test_oracle303.py"], dst, env)
        replay = run([PY, "solve303.py", str(ROOT)], dst, env, timeout=300)
        require(replay == (dst/"REPORT-303.json").read_bytes(), "CP303 placement-cover observations drift")
    elif n == "302":
        name = "docs/placement-family.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP302 result document drift")
        require((dst/"REGISTRATION-302.json").read_bytes() ==
                (ROOT/"configs/placement-family.json").read_bytes(), "CP302 registration drift")
        run([PY, "test_oracle302.py"], dst, env)
        replay = run([PY, "solve302.py", str(ROOT)], dst, env, timeout=300)
        require(replay == (dst/"REPORT-302.json").read_bytes(), "CP302 placement-family observations drift")
    elif n == "301":
        name = "docs/cap-rotation.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP301 result document drift")
        require((dst/"REGISTRATION-301.json").read_bytes() ==
                (ROOT/"configs/cap-rotation.json").read_bytes(), "CP301 registration drift")
        run([PY, "test_oracle301.py"], dst, env)
        replay = run([PY, "solve301.py", str(ROOT)], dst, env, timeout=300)
        require(replay == (dst/"REPORT-301.json").read_bytes(), "CP301 cap-rotation observations drift")
    elif n == "300":
        name = "docs/cap-margin.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP300 result document drift")
        require((dst/"REGISTRATION-300.json").read_bytes() ==
                (ROOT/"configs/cap-margin.json").read_bytes(), "CP300 registration drift")
        run([PY, "test_oracle300.py"], dst, env)
        replay = run([PY, "solve300.py", str(ROOT)], dst, env, timeout=300)
        require(replay == (dst/"REPORT-300.json").read_bytes(), "CP300 cap-margin observations drift")
    elif n == "299":
        name = "docs/shared-prefix.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP299 result document drift")
        require((dst/"REGISTRATION-299.json").read_bytes() ==
                (ROOT/"configs/shared-prefix.json").read_bytes(), "CP299 registration drift")
        run([PY, "test_oracle299.py"], dst, env)
        replay = run([PY, "solve299.py", str(ROOT)], dst, env, timeout=300)
        require(replay == (dst/"REPORT-299.json").read_bytes(), "CP299 shared-prefix observations drift")
    elif n == "298":
        name = "docs/pool-feedback.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP298 result document drift")
        require((dst/"REGISTRATION-298.json").read_bytes() ==
                (ROOT/"configs/pool-feedback.json").read_bytes(), "CP298 registration drift")
        run([PY, "test_oracle298.py"], dst, env)
        replay = run([PY, "solve298.py", str(ROOT)], dst, env, timeout=300)
        require(replay == (dst/"REPORT-298.json").read_bytes(), "CP298 pool-feedback observations drift")
    elif n == "297":
        name = "docs/feedback-isolation.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP297 result document drift")
        require((dst/"REGISTRATION-297.json").read_bytes() ==
                (ROOT/"configs/feedback-isolation.json").read_bytes(), "CP297 registration drift")
        replay = run([PY, "solve297.py", str(ROOT)], dst, env, timeout=300)
        require(replay == (dst/"REPORT-297.json").read_bytes(), "CP297 feedback-isolation observations drift")
    elif n == "296":
        name = "docs/sequential-disclosure.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP296 result document drift")
        require((dst/"REGISTRATION-296.json").read_bytes() ==
                (ROOT/"configs/sequential-disclosure.json").read_bytes(), "CP296 registration drift")
        replay = run([PY, "solve296.py", str(ROOT)], dst, env, timeout=300)
        require(replay == (dst/"REPORT-296.json").read_bytes(), "CP296 sequential-disclosure observations drift")
    elif n == "295":
        name = "docs/frozen-disclosure.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP295 result document drift")
        require((dst/"REGISTRATION-295.json").read_bytes() ==
                (ROOT/"configs/frozen-disclosure.json").read_bytes(), "CP295 registration drift")
        replay = run([PY, "solve295.py", str(ROOT)], dst, env, timeout=300)
        require(replay == (dst/"REPORT-295.json").read_bytes(), "CP295 frozen-disclosure observations drift")
    elif n == "294":
        name = "docs/floor-frontier.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP294 result document drift")
        require((dst/"REGISTRATION-294.json").read_bytes() ==
                (ROOT/"configs/floor-frontier.json").read_bytes(), "CP294 registration drift")
        replay = run([PY, "solve294.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-294.json").read_bytes(), "CP294 floor-frontier observations drift")
    elif n == "293":
        name = "docs/plan-screen.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP293 result document drift")
        require((dst/"REGISTRATION-293.json").read_bytes() ==
                (ROOT/"configs/plan-screen.json").read_bytes(), "CP293 registration drift")
        replay = run([PY, "solve293.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-293.json").read_bytes(), "CP293 plan-screen observations drift")
    elif n == "292":
        name = "docs/sparse-audit.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP292 result document drift")
        require((dst/"REGISTRATION-292.json").read_bytes() ==
                (ROOT/"configs/sparse-audit.json").read_bytes(), "CP292 registration drift")
        replay = run([PY, "solve292.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-292.json").read_bytes(), "CP292 sparse-audit observations drift")
    elif n == "291":
        name = "docs/worst-support.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP291 result document drift")
        require((dst/"REGISTRATION-291.json").read_bytes() ==
                (ROOT/"configs/worst-support.json").read_bytes(), "CP291 registration drift")
        replay = run([PY, "solve291.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-291.json").read_bytes(), "CP291 worst-support observations drift")
    elif n == "290":
        name = "docs/paired-delta.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP290 result document drift")
        require((dst/"REGISTRATION-290.json").read_bytes() ==
                (ROOT/"configs/paired-delta.json").read_bytes(), "CP290 registration drift")
        replay = run([PY, "solve290.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-290.json").read_bytes(), "CP290 paired-delta observations drift")
    elif n == "289":
        name = "docs/label-weight.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP289 result document drift")
        require((dst/"REGISTRATION-289.json").read_bytes() ==
                (ROOT/"configs/label-weight.json").read_bytes(), "CP289 registration drift")
        replay = run([PY, "solve289.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-289.json").read_bytes(), "CP289 label-weight observations drift")
    elif n == "288":
        name = "docs/weighted-floor.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP288 result document drift")
        require((dst/"REGISTRATION-288.json").read_bytes() ==
                (ROOT/"configs/weighted-floor.json").read_bytes(), "CP288 registration drift")
        replay = run([PY, "solve288.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-288.json").read_bytes(), "CP288 weighted-floor observations drift")
    elif n == "287":
        name = "docs/partial-floor.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP287 result document drift")
        require((dst/"REGISTRATION-287.json").read_bytes() ==
                (ROOT/"configs/partial-floor.json").read_bytes(), "CP287 registration drift")
        replay = run([PY, "solve287.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-287.json").read_bytes(), "CP287 partial-floor observations drift")
    elif n == "286":
        env["CP286_ROOT"] = str(ROOT)
        name = "docs/activation-regret.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP286 result document drift")
        require((dst/"REGISTRATION-286.json").read_bytes() ==
                (ROOT/"configs/activation-regret.json").read_bytes(), "CP286 registration drift")
        replay = run([PY, "solve286.py", str(ROOT), "rows.jsonl"], dst, env)
        require(replay == (dst/"REPORT-286.json").read_bytes(), "CP286 activation regret observations drift")
        run([PY, "oracle286.py", "rows.jsonl", "REPORT-286.json"], dst, env)
    elif n == "285":
        env["CP285_ROOT"] = str(ROOT)
        name = "docs/two-mark-repair.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP285 result document drift")
        require((dst/"REGISTRATION-285.json").read_bytes() ==
                (ROOT/"configs/two-mark-repair.json").read_bytes(), "CP285 registration drift")
        replay = run([PY, "solve285.py", str(ROOT), "rows.jsonl"], dst, env)
        require(replay == (dst/"REPORT-285.json").read_bytes(), "CP285 two-mark repair observations drift")
        run([PY, "oracle285.py", "rows.jsonl", "REPORT-285.json"], dst, env)
    elif n == "284":
        env["CP284_ROOT"] = str(ROOT)
        name = "docs/mistaken-marks.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP284 result document drift")
        require((dst/"REGISTRATION-284.json").read_bytes() ==
                (ROOT/"configs/mistaken-marks.json").read_bytes(), "CP284 registration drift")
        replay = run([PY, "solve284.py", str(ROOT), "rows.jsonl"], dst, env)
        require(replay == (dst/"REPORT-284.json").read_bytes(), "CP284 mistaken-mark observations drift")
        run([PY, "oracle284.py", "rows.jsonl", "REPORT-284.json"], dst, env)
    elif n == "283":
        env["CP283_ROOT"] = str(ROOT)
        name = "docs/score-blind-tiebreaks.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP283 result document drift")
        require((dst/"REGISTRATION-283.json").read_bytes() ==
                (ROOT/"configs/score-blind-tiebreaks.json").read_bytes(), "CP283 registration drift")
        replay = run([PY, "solve283.py", str(ROOT), "rows.jsonl"], dst, env)
        require(replay == (dst/"REPORT-283.json").read_bytes(), "CP283 score-blind observations drift")
        run([PY, "oracle283.py", "rows.jsonl", "REPORT-283.json"], dst, env)
    elif n == "282":
        env["CP282_ROOT"] = str(ROOT)
        name = "docs/cross-basis-regret.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP282 result document drift")
        require((dst/"REGISTRATION-282.json").read_bytes() ==
                (ROOT/"configs/cross-basis-regret.json").read_bytes(), "CP282 registration drift")
        replay = run([PY, "solve282.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-282.json").read_bytes(), "CP282 cross basis regret results drift")
    elif n == "281":
        env["CP281_ROOT"] = str(ROOT)
        name = "docs/conditional-live-demand.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP281 result document drift")
        require((dst/"REGISTRATION-281.json").read_bytes() ==
                (ROOT/"configs/conditional-live-demand.json").read_bytes(), "CP281 registration drift")
        replay = run([PY, "solve281.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-281.json").read_bytes(), "CP281 conditional live demand results drift")
    elif n == "280":
        env["CP280_ROOT"] = str(ROOT)
        name = "docs/forced-loss-waiver-counts.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP280 result document drift")
        require((dst/"REGISTRATION-280.json").read_bytes() ==
                (ROOT/"configs/forced-loss-waiver-counts.json").read_bytes(), "CP280 registration drift")
        replay = run([PY, "solve280.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-280.json").read_bytes(), "CP280 forced loss waiver results drift")
    elif n == "279":
        env["CP279_ROOT"] = str(ROOT)
        name = "docs/forced-removal-coverage.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP279 result document drift")
        require((dst/"REGISTRATION-279.json").read_bytes() ==
                (ROOT/"configs/forced-removal-coverage.json").read_bytes(), "CP279 registration drift")
        replay = run([PY, "solve279.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-279.json").read_bytes(), "CP279 forced removal results drift")
    elif n == "278":
        env["CP278_ROOT"] = str(ROOT)
        name = "docs/alternative-stock-swaps.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP278 result document drift")
        require((dst/"REGISTRATION-278.json").read_bytes() ==
                (ROOT/"configs/alternative-stock-swaps.json").read_bytes(), "CP278 registration drift")
        replay = run([PY, "solve278.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-278.json").read_bytes(), "CP278 alternative swap results drift")
    elif n == "277":
        env["CP277_ROOT"] = str(ROOT)
        name = "docs/permanent-stock-swaps.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP277 result document drift")
        require((dst/"REGISTRATION-277.json").read_bytes() ==
                (ROOT/"configs/permanent-stock-swaps.json").read_bytes(), "CP277 registration drift")
        replay = run([PY, "solve277.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-277.json").read_bytes(), "CP277 permanent swap results drift")
    elif n == "276":
        env["CP276_ROOT"] = str(ROOT)
        name = "docs/activation-clause-necessity.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP276 result document drift")
        require((dst/"REGISTRATION-276.json").read_bytes() ==
                (ROOT/"configs/activation-clause-necessity.json").read_bytes(), "CP276 registration drift")
        replay = run([PY, "solve276.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-276.json").read_bytes(), "CP276 activation clause results drift")
    elif n == "275":
        env["CP275_ROOT"] = str(ROOT)
        name = "docs/activation-gap-diagnosis.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP275 result document drift")
        require((dst/"REGISTRATION-275.json").read_bytes() ==
                (ROOT/"configs/activation-gap-diagnosis.json").read_bytes(), "CP275 registration drift")
        replay = run([PY, "solve275.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-275.json").read_bytes(), "CP275 activation gap results drift")
    elif n == "274":
        env["CP274_ROOT"] = str(ROOT)
        name = "docs/all-pair-activation-screen.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP274 result document drift")
        require((dst/"REGISTRATION-274.json").read_bytes() ==
                (ROOT/"configs/all-pair-activation-screen.json").read_bytes(), "CP274 registration drift")
        replay = run([PY, "solve274.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-274.json").read_bytes(), "CP274 all-pair activation results drift")
    elif n == "273":
        env["CP273_ROOT"] = str(ROOT)
        name = "docs/simultaneous-activation-load.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP273 result document drift")
        require((dst/"REGISTRATION-273.json").read_bytes() ==
                (ROOT/"configs/simultaneous-activation-load.json").read_bytes(), "CP273 registration drift")
        replay = run([PY, "solve273.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-273.json").read_bytes(), "CP273 simultaneous activation results drift")
    elif n == "272":
        env["CP272_ROOT"] = str(ROOT)
        name = "docs/activation-repair-frontier.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP272 result document drift")
        require((dst/"REGISTRATION-272.json").read_bytes() ==
                (ROOT/"configs/activation-repair-frontier.json").read_bytes(), "CP272 registration drift")
        replay = run([PY, "solve272.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-272.json").read_bytes(), "CP272 activation repair results drift")
    elif n == "271":
        env["CP271_ROOT"] = str(ROOT)
        name = "docs/uneven-activation-load.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP271 result document drift")
        require((dst/"REGISTRATION-271.json").read_bytes() ==
                (ROOT/"configs/uneven-activation-load.json").read_bytes(), "CP271 registration drift")
        replay = run([PY, "solve271.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-271.json").read_bytes(), "CP271 uneven activation results drift")
    elif n == "270":
        env["CP270_ROOT"] = str(ROOT)
        name = "docs/minimal-reserve-coverage.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP270 result document drift")
        require((dst/"REGISTRATION-270.json").read_bytes() ==
                (ROOT/"configs/minimal-reserve-coverage.json").read_bytes(), "CP270 registration drift")
        replay = run([PY, "solve270.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-270.json").read_bytes(), "CP270 minimal reserve results drift")
    elif n == "269":
        env["CP269_ROOT"] = str(ROOT)
        name = "docs/weighted-reserve-cost.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP269 result document drift")
        require((dst/"REGISTRATION-269.json").read_bytes() ==
                (ROOT/"configs/weighted-reserve-cost.json").read_bytes(), "CP269 registration drift")
        replay = run([PY, "solve269.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-269.json").read_bytes(), "CP269 weighted reserve results drift")
    elif n == "268":
        env["CP268_ROOT"] = str(ROOT)
        name = "docs/active-reserve-switching.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP268 result document drift")
        require((dst/"REGISTRATION-268.json").read_bytes() ==
                (ROOT/"configs/active-reserve-switching.json").read_bytes(), "CP268 registration drift")
        replay = run([PY, "solve268.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-268.json").read_bytes(), "CP268 reserve and switching results drift")
    elif n == "267":
        env["CP267_ROOT"] = str(ROOT)
        name = "docs/partial-transfer-disclosure.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP267 result document drift")
        require((dst/"REGISTRATION-267.json").read_bytes() ==
                (ROOT/"configs/partial-transfer-disclosure.json").read_bytes(), "CP267 registration drift")
        replay = run([PY, "solve267.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-267.json").read_bytes(), "CP267 partial-disclosure results drift")
    elif n == "266":
        env["CP266_ROOT"] = str(ROOT)
        name = "docs/fixed-transfer-portfolio.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP266 result document drift")
        require((dst/"REGISTRATION-266.json").read_bytes() ==
                (ROOT/"configs/fixed-transfer-portfolio.json").read_bytes(), "CP266 registration drift")
        replay = run([PY, "solve266.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-266.json").read_bytes(), "CP266 fixed portfolio results drift")
    elif n == "265":
        env["CP265_ROOT"] = str(ROOT)
        name = "docs/partial-band-transfer.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP265 result document drift")
        require((dst/"REGISTRATION-265.json").read_bytes() ==
                (ROOT/"configs/partial-band-transfer.json").read_bytes(), "CP265 registration drift")
        replay = run([PY, "solve265.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-265.json").read_bytes(), "CP265 partial transfer results drift")
    elif n == "264":
        env["CP264_ROOT"] = str(ROOT)
        name = "docs/price-band-edge-sensitivity.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP264 result document drift")
        require((dst/"REGISTRATION-264.json").read_bytes() ==
                (ROOT/"configs/price-band-edge-sensitivity.json").read_bytes(), "CP264 registration drift")
        replay = run([PY, "solve264.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-264.json").read_bytes(), "CP264 price-band edge results drift")
    elif n == "263":
        env["CP263_ROOT"] = str(ROOT)
        name = "docs/menu-clause-certificates.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP263 result document drift")
        require((dst/"REGISTRATION-263.json").read_bytes() ==
                (ROOT/"configs/menu-clause-certificates.json").read_bytes(), "CP263 registration drift")
        replay = run([PY, "solve263.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-263.json").read_bytes(), "CP263 clause certificates drift")
    elif n == "262":
        env["CP262_ROOT"] = str(ROOT)
        name = "docs/paired-menu-omissions.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP262 result document drift")
        require((dst/"REGISTRATION-262.json").read_bytes() ==
                (ROOT/"configs/paired-menu-omissions.json").read_bytes(), "CP262 registration drift")
        replay = run([PY, "solve262.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-262.json").read_bytes(), "CP262 paired-omission observations drift")
    elif n == "261":
        env["CP261_ROOT"] = str(ROOT)
        name = "docs/correlated-menu-omissions.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP261 result document drift")
        require((dst/"REGISTRATION-261.json").read_bytes() ==
                (ROOT/"configs/correlated-menu-omissions.json").read_bytes(), "CP261 registration drift")
        replay = run([PY, "solve261.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-261.json").read_bytes(), "CP261 group-omission observations drift")
    elif n == "260":
        env["CP260_ROOT"] = str(ROOT)
        name = "docs/menu-omission-capacity.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP260 result document drift")
        require((dst/"REGISTRATION-260.json").read_bytes() ==
                (ROOT/"configs/menu-omission-capacity.json").read_bytes(), "CP260 registration drift")
        replay = run([PY, "solve260.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-260.json").read_bytes(), "CP260 menu-omission observations drift")
    elif n == "259":
        env["CP259_ROOT"] = str(ROOT)
        name = "docs/one-menu-removal.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP259 result document drift")
        require((dst/"REGISTRATION-259.json").read_bytes() ==
                (ROOT/"configs/one-menu-removal.json").read_bytes(), "CP259 registration drift")
        replay = run([PY, "solve259.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-259.json").read_bytes(), "CP259 one-menu removal observations drift")
    elif n == "258":
        env["CP258_ROOT"] = str(ROOT)
        name = "docs/minimum-outsider-portfolios.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP258 result document drift")
        require((dst/"REGISTRATION-258.json").read_bytes() ==
                (ROOT/"configs/minimum-outsider-portfolios.json").read_bytes(), "CP258 registration drift")
        replay = run([PY, "solve258.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-258.json").read_bytes(), "CP258 minimum menu portfolio observations drift")
    elif n == "257":
        env["CP257_ROOT"] = str(ROOT)
        name = "docs/outsider-menu-coverage.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP257 result document drift")
        require((dst/"REGISTRATION-257.json").read_bytes() ==
                (ROOT/"configs/outsider-menu-coverage.json").read_bytes(), "CP257 registration drift")
        replay = run([PY, "solve257.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-257.json").read_bytes(), "CP257 outsider menu coverage observations drift")
    elif n == "256":
        env["CP256_ROOT"] = str(ROOT)
        name = "docs/expanded-menu-payment-support.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP256 result document drift")
        require((dst/"REGISTRATION-256.json").read_bytes() ==
                (ROOT/"configs/expanded-menu-payment-support.json").read_bytes(), "CP256 registration drift")
        replay = run([PY, "solve256.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-256.json").read_bytes(), "CP256 expanded menu support observations drift")
    elif n == "255":
        env["CP255_ROOT"] = str(ROOT)
        name = "docs/coarse-payment-signals.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP255 result document drift")
        require((dst/"REGISTRATION-255.json").read_bytes() ==
                (ROOT/"configs/coarse-payment-signals.json").read_bytes(), "CP255 registration drift")
        replay = run([PY, "solve255.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-255.json").read_bytes(), "CP255 coarse payment signal observations drift")
    elif n == "254":
        env["CP254_ROOT"] = str(ROOT)
        name = "docs/unnamed-payment-composition.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP254 result document drift")
        require((dst/"REGISTRATION-254.json").read_bytes() ==
                (ROOT/"configs/unnamed-payment-composition.json").read_bytes(), "CP254 registration drift")
        replay = run([PY, "solve254.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-254.json").read_bytes(), "CP254 unnamed payment composition observations drift")
    elif n == "253":
        env["CP253_ROOT"] = str(ROOT)
        name = "docs/unnamed-payment-count.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP253 result document drift")
        require((dst/"REGISTRATION-253.json").read_bytes() ==
                (ROOT/"configs/unnamed-payment-count.json").read_bytes(), "CP253 registration drift")
        replay = run([PY, "solve253.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-253.json").read_bytes(), "CP253 unnamed payment count observations drift")
    elif n == "252":
        env["CP252_ROOT"] = str(ROOT)
        name = "docs/joint-settlement-buckets.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP252 result document drift")
        require((dst/"REGISTRATION-252.json").read_bytes() ==
                (ROOT/"configs/joint-settlement-buckets.json").read_bytes(), "CP252 registration drift")
        replay = run([PY, "solve252.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-252.json").read_bytes(), "CP252 joint settlement observations drift")
    elif n == "251":
        env["CP251_ROOT"] = str(ROOT)
        name = "docs/grant-scope-cash-buckets.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP251 result document drift")
        require((dst/"REGISTRATION-251.json").read_bytes() ==
                (ROOT/"configs/grant-scope-cash-buckets.json").read_bytes(), "CP251 registration drift")
        replay = run([PY, "solve251.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-251.json").read_bytes(), "CP251 cash-bucket observations drift")
    elif n == "250":
        env["CP250_ROOT"] = str(ROOT)
        name = "docs/certified-scheduled-quote.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP250 result document drift")
        require((dst/"REGISTRATION-250.json").read_bytes() ==
                (ROOT/"configs/certified-scheduled-quote.json").read_bytes(), "CP250 registration drift")
        replay = run([PY, "solve250.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-250.json").read_bytes(), "CP250 certificate observations drift")
    elif n == "249":
        env["CP249_ROOT"] = str(ROOT)
        name = "docs/paired-quote-error.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP249 result document drift")
        require((dst/"REGISTRATION-249.json").read_bytes() ==
                (ROOT/"configs/paired-quote-error.json").read_bytes(), "CP249 registration drift")
        replay = run([PY, "solve249.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-249.json").read_bytes(), "CP249 paired quote observations drift")
    elif n == "248":
        env["CP248_ROOT"] = str(ROOT)
        name = "docs/bounded-quote-error.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP248 result document drift")
        require((dst/"REGISTRATION-248.json").read_bytes() ==
                (ROOT/"configs/bounded-quote-error.json").read_bytes(), "CP248 registration drift")
        replay = run([PY, "solve248.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-248.json").read_bytes(), "CP248 bounded quote observations drift")
    elif n == "247":
        env["CP247_ROOT"] = str(ROOT)
        name = "docs/cross-field-disclosure.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP247 result document drift")
        require((dst/"REGISTRATION-247.json").read_bytes() ==
                (ROOT/"configs/cross-field-disclosure.json").read_bytes(), "CP247 registration drift")
        replay = run([PY, "solve247.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-247.json").read_bytes(), "CP247 quote/ledger field tradeoffs drift")
    elif n == "246":
        env["CP246_ROOT"] = str(ROOT)
        name = "docs/partial-price-disclosure.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP246 result document drift")
        require((dst/"REGISTRATION-246.json").read_bytes() ==
                (ROOT/"configs/partial-price-disclosure.json").read_bytes(), "CP246 registration drift")
        replay = run([PY, "solve246.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-246.json").read_bytes(), "CP246 quote disclosure observations drift")
    elif n == "245":
        env["CP245_ROOT"] = str(ROOT)
        name = "docs/hidden-price-menu.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP245 result document drift")
        require((dst/"REGISTRATION-245.json").read_bytes() ==
                (ROOT/"configs/hidden-price-menu.json").read_bytes(), "CP245 registration drift")
        replay = run([PY, "solve245.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-245.json").read_bytes(), "CP245 hidden-menu observations drift")
    elif n == "244":
        env["CP244_ROOT"] = str(ROOT)
        name = "docs/three-rule-disclosure-budgets.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP244 result document drift")
        require((dst/"REGISTRATION-244.json").read_bytes() ==
                (ROOT/"configs/three-rule-disclosure-budgets.json").read_bytes(), "CP244 registration drift")
        replay = run([PY, "solve244.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-244.json").read_bytes(), "CP244 three-rule report budgets drift")
    elif n == "243":
        env["CP243_ROOT"] = str(ROOT)
        name = "docs/second-failure-stop.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP243 result document drift")
        require((dst/"REGISTRATION-243.json").read_bytes() ==
                (ROOT/"configs/second-failure-stop.json").read_bytes(), "CP243 registration drift")
        replay = run([PY, "solve243.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-243.json").read_bytes(), "CP243 second-stop observations drift")
    elif n == "242":
        env["CP242_ROOT"] = str(ROOT)
        name = "docs/mixed-report-field-budgets.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP242 result document drift")
        require((dst/"REGISTRATION-242.json").read_bytes() ==
                (ROOT/"configs/mixed-report-field-budgets.json").read_bytes(), "CP242 registration drift")
        replay = run([PY, "solve242.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-242.json").read_bytes(), "CP242 mixed report field budgets drift")
    elif n == "241":
        env["CP241_ROOT"] = str(ROOT)
        name = "docs/missing-balance-fields.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP241 result document drift")
        require((dst/"REGISTRATION-241.json").read_bytes() ==
                (ROOT/"configs/missing-balance-fields.json").read_bytes(), "CP241 registration drift")
        replay = run([PY, "solve241.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-241.json").read_bytes(), "CP241 missing-balance observations drift")
    elif n == "240":
        env["CP240_ROOT"] = str(ROOT)
        name = "docs/attempt-presence-subsets.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP240 result document drift")
        require((dst/"REGISTRATION-240.json").read_bytes() ==
                (ROOT/"configs/attempt-presence-subsets.json").read_bytes(), "CP240 registration drift")
        replay = run([PY, "solve240.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-240.json").read_bytes(), "CP240 attempt-presence subsets drift")
    elif n == "239":
        env["CP239_ROOT"] = str(ROOT)
        name = "docs/stop-or-skip.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP239 result document drift")
        require((dst/"REGISTRATION-239.json").read_bytes() ==
                (ROOT/"configs/stop-or-skip.json").read_bytes(), "CP239 registration drift")
        replay = run([PY, "review239.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-239.json").read_bytes(), "CP239 stop-or-skip comparison classes drift")
    elif n == "238":
        env["CP238_ROOT"] = str(ROOT)
        name = "docs/settlement-day-coverage.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP238 result document drift")
        require((dst/"REGISTRATION-238.json").read_bytes() ==
                (ROOT/"configs/settlement-day-coverage.json").read_bytes(), "CP238 registration drift")
        replay = run([PY, "review238.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-238.json").read_bytes(), "CP238 settlement-day coverage classes drift")
    elif n == "237":
        env["CP237_ROOT"] = str(ROOT)
        name = "docs/delayed-first-payment.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP237 result document drift")
        require((dst/"REGISTRATION-237.json").read_bytes() ==
                (ROOT/"configs/delayed-first-payment.json").read_bytes(), "CP237 registration drift")
        replay = run([PY, "review237.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-237.json").read_bytes(), "CP237 delayed first payment classes drift")
    elif n == "236":
        env["CP236_ROOT"] = str(ROOT)
        name = "docs/payment-observation-lattice.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP236 result document drift")
        require((dst/"REGISTRATION-236.json").read_bytes() ==
                (ROOT/"configs/payment-observation-lattice.json").read_bytes(), "CP236 registration drift")
        replay = run([PY, "review236.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-236.json").read_bytes(), "CP236 payment lattice classes drift")
    elif n == "235":
        env["CP235_ROOT"] = str(ROOT)
        name = "docs/single-payment-observation.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP235 result document drift")
        require((dst/"REGISTRATION-235.json").read_bytes() ==
                (ROOT/"configs/single-payment-observation.json").read_bytes(), "CP235 registration drift")
        replay = run([PY, "review235.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-235.json").read_bytes(), "CP235 single-observation classes drift")
    elif n == "234":
        name = "docs/payment-report-identification.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP234 result document drift")
        require((dst/"REGISTRATION-234.json").read_bytes() ==
                (ROOT/"configs/payment-report-identification.json").read_bytes(), "CP234 registration drift")
        replay = run([PY, "review234.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-234.json").read_bytes(), "CP234 cutoff classes drift")
    elif n == "233":
        name = "docs/arrears-order-identification.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP233 result document drift")
        require((dst/"REGISTRATION-233.json").read_bytes() ==
                (ROOT/"configs/arrears-order-identification.json").read_bytes(), "CP233 registration drift")
        replay = run([PY, "review233.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-233.json").read_bytes(), "CP233 arrears source or cutoffs drift")
    elif n == "232":
        name = "docs/purpose-weight-thresholds.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP232 result document drift")
        require((dst/"REGISTRATION-232.json").read_bytes() ==
                (ROOT/"configs/purpose-weight-thresholds.json").read_bytes(), "CP232 registration drift")
        replay = run([PY, "review232.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-232.json").read_bytes(), "CP232 purpose-weight report drift")
    elif n == "231":
        name = "docs/three-claim-bundles.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP231 result document drift")
        require((dst/"REGISTRATION-231.json").read_bytes() ==
                (ROOT/"configs/three-claim-bundles.json").read_bytes(), "CP231 registration drift")
        replay = run([PY, "review231.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-231.json").read_bytes(), "CP231 exact bundle report drift")
    elif n == "230":
        name = "docs/matched-cash-payment-order.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP230 result document drift")
        require((dst/"REGISTRATION-230.json").read_bytes() ==
                (ROOT/"configs/matched-cash-payment-order.json").read_bytes(), "CP230 registration drift")
        replay = run([PY, "review230.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-230.json").read_bytes(), "CP230 exact priority report drift")
    elif n == "229":
        name = "docs/prefix-cash-ledger.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP229 result document drift")
        require((dst/"REGISTRATION-229.json").read_bytes() ==
                (ROOT/"configs/prefix-cash-ledger.json").read_bytes(), "CP229 registration drift")
        replay = run([PY, "review229.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-229.json").read_bytes(), "CP229 exact prefix report drift")
    elif n == "228":
        name = "docs/payment-clock-admission.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP228 result document drift")
        require((dst/"REGISTRATION-228.json").read_bytes() ==
                (ROOT/"configs/payment-clock-admission.json").read_bytes(), "CP228 registration drift")
        replay = run([PY, "review228.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-228.json").read_bytes(), "CP228 exact admission report drift")
    elif n == "227":
        name = "docs/public-payment-asof.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP227 result document drift")
        require((dst/"REGISTRATION-227.json").read_bytes() ==
                (ROOT/"configs/public-payment-asof.json").read_bytes(), "CP227 registration drift")
        replay = run([PY, "review227.py", str(ROOT)], dst, env)
        require(replay == (dst/"REPORT-227.json").read_bytes(), "CP227 exact dated evidence report drift")
    elif n == "226":
        name = "docs/strict-material-switch-line.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP226 result document drift")
        require((dst/"REGISTRATION-226.json").read_bytes() ==
                (ROOT/"configs/strict-material-switch-line.json").read_bytes(), "CP226 registration drift")
        replay = run([PY, "review226.py", str(ROOT), "--model", "model.actual"], dst, env)
        require(replay == (dst/"REPORT-226.json").read_bytes(), "CP226 report drift")
        require((dst/"model.actual").read_bytes() == (dst/"MODEL-226.json").read_bytes(),
                "CP226 exact switch-line certificate drift")
    elif n == "225":
        name = "docs/occasional-verification-disclosure.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP225 result document drift")
        require((dst/"REGISTRATION-225.json").read_bytes() ==
                (ROOT/"configs/occasional-verification-disclosure.json").read_bytes(), "CP225 registration drift")
        replay = run([PY, "review225.py", str(ROOT), "--model", "model.actual"], dst, env)
        require(replay == (dst/"REPORT-225.json").read_bytes(), "CP225 report drift")
        require((dst/"model.actual").read_bytes() == (dst/"MODEL-225.json").read_bytes(),
                "CP225 exact reveal-switch certificate drift")
    elif n == "224":
        name = "docs/anonymous-verification-labels.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP224 result document drift")
        require((dst/"REGISTRATION-224.json").read_bytes() ==
                (ROOT/"configs/anonymous-verification-labels.json").read_bytes(), "CP224 registration drift")
        replay = run([PY, "review224.py", str(ROOT), "--model", "model.actual"], dst, env)
        require(replay == (dst/"REPORT-224.json").read_bytes(), "CP224 report drift")
        require((dst/"model.actual").read_bytes() == (dst/"MODEL-224.json").read_bytes(),
                "CP224 exact anonymous label certificate drift")
    elif n == "223":
        name = "docs/verification-eligibility-disclosure.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP223 result document drift")
        require((dst/"REGISTRATION-223.json").read_bytes() ==
                (ROOT/"configs/verification-eligibility-disclosure.json").read_bytes(), "CP223 registration drift")
        replay = run([PY, "review223.py", str(ROOT), "--model", "model.actual"], dst, env)
        require(replay == (dst/"REPORT-223.json").read_bytes(), "CP223 report drift")
        require((dst/"model.actual").read_bytes() == (dst/"MODEL-223.json").read_bytes(),
                "CP223 exact eligibility disclosure certificate drift")
    elif n == "222":
        name = "docs/award-conditioned-release.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP222 result document drift")
        require((dst/"REGISTRATION-222.json").read_bytes() ==
                (ROOT/"configs/award-conditioned-release.json").read_bytes(), "CP222 registration drift")
        replay = run([PY, "review222.py", str(ROOT), "--model", "model.actual"], dst, env)
        require(replay == (dst/"REPORT-222.json").read_bytes(), "CP222 report drift")
        require((dst/"model.actual").read_bytes() == (dst/"MODEL-222.json").read_bytes(),
                "CP222 exact public cash release certificate drift")
    elif n == "221":
        name = "docs/seat-confirmation-cash.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP221 result document drift")
        require((dst/"REGISTRATION-221.json").read_bytes() ==
                (ROOT/"configs/seat-confirmation-cash.json").read_bytes(), "CP221 registration drift")
        replay = run([PY, "review221.py", str(ROOT), "--model", "model.actual"], dst, env)
        require(replay == (dst/"REPORT-221.json").read_bytes(), "CP221 report drift")
        require((dst/"model.actual").read_bytes() == (dst/"MODEL-221.json").read_bytes(),
                "CP221 exact seat cash certificate drift")
    elif n == "220":
        name = "docs/confirmation-cash-region.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP220 result document drift")
        require((dst/"REGISTRATION-220.json").read_bytes() ==
                (ROOT/"configs/confirmation-cash-region.json").read_bytes(), "CP220 registration drift")
        replay = run([PY, "review220.py", str(ROOT), "--model", "model.actual"], dst, env)
        require(replay == (dst/"REPORT-220.json").read_bytes(), "CP220 report drift")
        require((dst/"model.actual").read_bytes() == (dst/"MODEL-220.json").read_bytes(),
                "CP220 exact cash region certificate drift")
    elif n == "219":
        name = "docs/owner-verification-wallet.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP219 result document drift")
        require((dst/"REGISTRATION-219.json").read_bytes() ==
                (ROOT/"configs/owner-verification-wallet.json").read_bytes(), "CP219 registration drift")
        replay = run([PY, "review219.py", str(ROOT), "--model", "model.actual"], dst, env)
        require(replay == (dst/"REPORT-219.json").read_bytes(), "CP219 report drift")
        require((dst/"model.actual").read_bytes() == (dst/"MODEL-219.json").read_bytes(),
                "CP219 exact owner verification wallet certificate drift")
    elif n == "218":
        name = "docs/voluntary-confirmation-toll-line.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP218 result document drift")
        require((dst/"REGISTRATION-218.json").read_bytes() ==
                (ROOT/"configs/voluntary-confirmation-toll-line.json").read_bytes(), "CP218 registration drift")
        replay = run([PY, "review218.py", str(ROOT), "--model", "model.actual"], dst, env)
        require(replay == (dst/"REPORT-218.json").read_bytes(), "CP218 report drift")
        require((dst/"model.actual").read_bytes() == (dst/"MODEL-218.json").read_bytes(),
                "CP218 exact confirmation toll line certificate drift")
    elif n == "217":
        name = "docs/voluntary-public-confirmation.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP217 result document drift")
        require((dst/"REGISTRATION-217.json").read_bytes() ==
                (ROOT/"configs/voluntary-public-confirmation.json").read_bytes(), "CP217 registration drift")
        replay = run([PY, "review217.py", str(ROOT), "--model", "model.actual"], dst, env)
        require(replay == (dst/"REPORT-217.json").read_bytes(), "CP217 report drift")
        require((dst/"model.actual").read_bytes() == (dst/"MODEL-217.json").read_bytes(),
                "CP217 exact voluntary confirmation certificate drift")
    elif n == "216":
        name = "docs/partial-blank-confirmation-line.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP216 result document drift")
        require((dst/"REGISTRATION-216.json").read_bytes() ==
                (ROOT/"configs/partial-blank-confirmation-line.json").read_bytes(), "CP216 registration drift")
        replay = run([PY, "review216.py", str(ROOT), "--model", "model.actual"], dst, env)
        require(replay == (dst/"REPORT-216.json").read_bytes(), "CP216 report drift")
        require((dst/"model.actual").read_bytes() == (dst/"MODEL-216.json").read_bytes(),
                "CP216 exact partial confirmation certificate drift")
    elif n == "215":
        name = "docs/blank-confirmation.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP215 result document drift")
        require((dst/"REGISTRATION-215.json").read_bytes() ==
                (ROOT/"configs/blank-confirmation.json").read_bytes(), "CP215 registration drift")
        replay = run([PY, "review215.py", str(ROOT), "--model", "model.actual"], dst, env)
        require(replay == (dst/"REPORT-215.json").read_bytes(), "CP215 report drift")
        require((dst/"model.actual").read_bytes() == (dst/"MODEL-215.json").read_bytes(),
                "CP215 exact blank confirmation certificate drift")
    elif n == "214":
        name = "docs/informative-silence-line.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP214 result document drift")
        require((dst/"REGISTRATION-214.json").read_bytes() ==
                (ROOT/"configs/informative-silence-line.json").read_bytes(), "CP214 registration drift")
        replay = run([PY, "review214.py", str(ROOT), "--model", "model.actual"], dst, env)
        require(replay == (dst/"REPORT-214.json").read_bytes(), "CP214 report drift")
        require((dst/"model.actual").read_bytes() == (dst/"MODEL-214.json").read_bytes(),
                "CP214 exact informative-silence certificate drift")
    elif n == "213":
        name = "docs/missing-funding-notice.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP213 result document drift")
        require((dst/"REGISTRATION-213.json").read_bytes() ==
                (ROOT/"configs/missing-funding-notice.json").read_bytes(), "CP213 registration drift")
        replay = run([PY, "review213.py", str(ROOT), "--model", "model.actual"], dst, env)
        require(replay == (dst/"REPORT-213.json").read_bytes(), "CP213 report drift")
        require((dst/"model.actual").read_bytes() == (dst/"MODEL-213.json").read_bytes(),
                "CP213 exact missing notice certificate drift")
    elif n == "212":
        name = "docs/funding-notice-error-mix-line.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP212 result document drift")
        require((dst/"REGISTRATION-212.json").read_bytes() ==
                (ROOT/"configs/funding-notice-error-mix-line.json").read_bytes(), "CP212 registration drift")
        replay = run([PY, "review212.py", str(ROOT), "--model", "model.actual"], dst, env)
        require(replay == (dst/"REPORT-212.json").read_bytes(), "CP212 report drift")
        require((dst/"model.actual").read_bytes() == (dst/"MODEL-212.json").read_bytes(),
                "CP212 exact error-mix certificate drift")
    elif n == "211":
        name = "docs/asymmetric-funding-notice.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP211 result document drift")
        require((dst/"REGISTRATION-211.json").read_bytes() ==
                (ROOT/"configs/asymmetric-funding-notice.json").read_bytes(), "CP211 registration drift")
        replay = run([PY, "review211.py", str(ROOT), "--model", "model.actual"], dst, env)
        require(replay == (dst/"REPORT-211.json").read_bytes(), "CP211 report drift")
        require((dst/"model.actual").read_bytes() == (dst/"MODEL-211.json").read_bytes(),
                "CP211 exact asymmetric notice drift")
    elif n == "210":
        name = "docs/funding-notice-accuracy-line.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP210 result document drift")
        require((dst/"REGISTRATION-210.json").read_bytes() ==
                (ROOT/"configs/funding-notice-accuracy-line.json").read_bytes(), "CP210 registration drift")
        replay = run([PY, "review210.py", str(ROOT), "--model", "model.actual"], dst, env)
        require(replay == (dst/"REPORT-210.json").read_bytes(), "CP210 report drift")
        require((dst/"model.actual").read_bytes() == (dst/"MODEL-210.json").read_bytes(),
                "CP210 exact accuracy line drift")
    elif n == "209":
        name = "docs/noisy-funding-notice.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP209 result document drift")
        require((dst/"REGISTRATION-209.json").read_bytes() ==
                (ROOT/"configs/noisy-funding-notice.json").read_bytes(), "CP209 registration drift")
        replay = run([PY, "review209.py", str(ROOT), "--model", "model.actual"], dst, env)
        require(replay == (dst/"REPORT-209.json").read_bytes(), "CP209 report drift")
        require((dst/"model.actual").read_bytes() == (dst/"MODEL-209.json").read_bytes(),
                "CP209 exact notice certificate drift")
    elif n == "208":
        name = "docs/grant-disclosure.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP208 result document drift")
        require((dst/"REGISTRATION-208.json").read_bytes() ==
                (ROOT/"configs/grant-disclosure.json").read_bytes(), "CP208 registration drift")
        replay = run([PY, "review208.py", str(ROOT), "--model", "model.actual"], dst, env)
        require(replay == (dst/"REPORT-208.json").read_bytes(), "CP208 report drift")
        require((dst/"model.actual").read_bytes() == (dst/"MODEL-208.json").read_bytes(),
                "CP208 exact disclosure certificate drift")
    elif n == "207":
        name = "docs/grant-fee-triangle.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP207 result document drift")
        require((dst/"REGISTRATION-207.json").read_bytes() ==
                (ROOT/"configs/grant-fee-triangle.json").read_bytes(), "CP207 registration drift")
        replay = run([PY, "review207.py", str(ROOT), "--model", "model.actual"], dst, env)
        require(replay == (dst/"REPORT-207.json").read_bytes(), "CP207 report drift")
        require((dst/"model.actual").read_bytes() == (dst/"MODEL-207.json").read_bytes(),
                "CP207 exact triangle certificate drift")
    elif n == "206":
        name = "docs/cash-one-fee-line.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP206 result document drift")
        require((dst/"REGISTRATION-206.json").read_bytes() ==
                (ROOT/"configs/cash-one-fee-line.json").read_bytes(), "CP206 registration drift")
        replay = run([PY, "review206.py", str(ROOT), "--model", "model.actual"], dst, env)
        require(replay == (dst/"REPORT-206.json").read_bytes(), "CP206 report drift")
        require((dst/"model.actual").read_bytes() == (dst/"MODEL-206.json").read_bytes(),
                "CP206 exact fee-line certificate drift")
    elif n == "205":
        name = "docs/cash-one-refusal.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP205 result document drift")
        require((dst/"REGISTRATION-205.json").read_bytes() ==
                (ROOT/"configs/cash-one-refusal.json").read_bytes(), "CP205 registration drift")
        replay = run([PY, "review205.py", str(ROOT), "--model", "model.actual"], dst, env)
        require(replay == (dst/"REPORT-205.json").read_bytes(), "CP205 report drift")
        require((dst/"model.actual").read_bytes() == (dst/"MODEL-205.json").read_bytes(),
                "CP205 exact matched refusal certificate drift")
    elif n == "204":
        name = "docs/grant-probability-line.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP204 result document drift")
        require((dst/"REGISTRATION-204.json").read_bytes() ==
                (ROOT/"configs/grant-probability-line.json").read_bytes(), "CP204 registration drift")
        replay = run([PY, "review204.py", str(ROOT), "--model", "model.actual"], dst, env)
        require(replay == (dst/"REPORT-204.json").read_bytes(), "CP204 report drift")
        require((dst/"model.actual").read_bytes() == (dst/"MODEL-204.json").read_bytes(),
                "CP204 exact grant-line certificate drift")
    elif n == "203":
        name = "docs/grant-upstream-support.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP203 result document drift")
        require((dst/"REGISTRATION-203.json").read_bytes() ==
                (ROOT/"configs/grant-upstream-support.json").read_bytes(), "CP203 registration drift")
        replay = run([PY, "review203.py", str(ROOT), "--model", "model.actual"], dst, env)
        require(replay == (dst/"REPORT-203.json").read_bytes(), "CP203 report drift")
        require((dst/"model.actual").read_bytes() == (dst/"MODEL-203.json").read_bytes(),
                "CP203 exact upstream support drift")
    elif n == "202":
        name = "docs/buyer-budget-pure-support.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP202 result document drift")
        registration = dst/"REGISTRATION-202.json"
        require(registration.read_bytes() ==
                (ROOT/"configs/buyer-budget-pure-support.json").read_bytes(),
                "CP202 registration drift")
        replay = run([PY, "review202.py", str(ROOT), "--model", "model.actual",
                      "--support", "support.actual"], dst, env)
        require(replay == (dst/"REPORT-202.json").read_bytes(), "CP202 report drift")
        b = (dst/"MODEL-202.json").read_bytes()
        require((dst/"model.actual").read_bytes() == b, "CP202 support model drift")
        require(sha((dst/"support.actual").read_bytes()) ==
                json.loads(b)["complete_support_sha256"], "CP202 named support drift")
    elif n == "201":
        name = "docs/buyer-cash-carry.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP201 result document drift")
        registration = dst/"REGISTRATION-201.json"
        require(registration.read_bytes() ==
                (ROOT/"configs/buyer-cash-carry.json").read_bytes(),
                "CP201 registration drift")
        replay = run([PY, "review201.py", str(ROOT), "--model", "model.actual"], dst, env)
        require(replay == (dst/"REPORT-201.json").read_bytes(), "CP201 report drift")
        require((dst/"model.actual").read_bytes() ==
                (dst/"MODEL-201.json").read_bytes(), "CP201 physical receipt or census drift")
    elif n == "200":
        name = "docs/buyer-reserve-funding.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP200 result document drift")
        registration = dst/"REGISTRATION-200.json"
        require(registration.read_bytes() ==
                (ROOT/"configs/buyer-reserve-funding.json").read_bytes(),
                "CP200 registration drift")
        replay = run([PY, "review200.py", str(ROOT), "--model", "model.actual"], dst, env)
        require(replay == (dst/"REPORT-200.json").read_bytes(), "CP200 report drift")
        require((dst/"model.actual").read_bytes() ==
                (dst/"MODEL-200.json").read_bytes(), "CP200 exact coefficients or certificates drift")
    elif n == "199":
        name = "docs/receipt-conditioned-funding.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP199 result document drift")
        registration = dst/"REGISTRATION-199.json"
        require(registration.read_bytes() ==
                (ROOT/"configs/receipt-conditioned-funding.json").read_bytes(),
                "CP199 registration drift")
        replay = run([PY, "review199.py", str(ROOT), "--model", "model.actual"], dst, env)
        require(replay == (dst/"REPORT-199.json").read_bytes(), "CP199 report drift")
        require((dst/"model.actual").read_bytes() ==
                (dst/"MODEL-199.json").read_bytes(), "CP199 exact coefficients or certificates drift")
    elif n == "198":
        name = "docs/joint-fee-funding-early-prices.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP198 result document drift")
        registration = dst/"REGISTRATION-198.json"
        require(registration.read_bytes() ==
                (ROOT/"configs/joint-fee-funding-early-prices.json").read_bytes(),
                "CP198 registration drift")
        replay = run([PY, "review198.py", str(ROOT), "--model", "model.actual"], dst, env)
        require(replay == (dst/"REPORT-198.json").read_bytes(), "CP198 joint H3 report drift")
        require((dst/"model.actual").read_bytes() ==
                (dst/"MODEL-198.json").read_bytes(), "CP198 exact hull values or certificates drift")
    elif n == "197":
        name = "docs/joint-fee-funding-arrangement.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP197 result document drift")
        registration = dst/"REGISTRATION-197.json"
        require(registration.read_bytes() ==
                (ROOT/"configs/joint-fee-funding-arrangement.json").read_bytes(),
                "CP197 registration drift")
        census = run([PY, "review197.py", str(ROOT), "--count"], dst, env)
        require(census == (dst/"PREFLIGHT-197.json").read_bytes(), "CP197 pre-support geometry drift")
        replay = run([PY, "review197.py", str(ROOT), "--model", "model.actual"], dst, env)
        require(replay == (dst/"REPORT-197.json").read_bytes(), "CP197 arrangement report drift")
        require((dst/"model.actual").read_bytes() ==
                (dst/"MODEL-197.json").read_bytes(), "CP197 exact cells or selector scores drift")
    elif n == "196":
        name = "docs/continuous-fixed-fee-funding.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP196 result document drift")
        registration = dst/"REGISTRATION-196.json"
        require(registration.read_bytes() ==
                (ROOT/"configs/continuous-fixed-fee-funding.json").read_bytes(),
                "CP196 registration drift")
        replay = run([PY, "review196.py", str(ROOT), "--model", "model.actual"], dst, env)
        require(replay == (dst/"REPORT-196.json").read_bytes(), "CP196 funding-line report drift")
        require((dst/"model.actual").read_bytes() ==
                (dst/"MODEL-196.json").read_bytes(), "CP196 affine roots, selectors or gains drift")
    elif n == "195":
        name = "docs/continuous-dry-fee-edge.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP195 result document drift")
        registration = dst/"REGISTRATION-195.json"
        require(registration.read_bytes() ==
                (ROOT/"configs/continuous-dry-fee-edge.json").read_bytes(),
                "CP195 registration drift")
        replay = run([PY, "review195.py", str(ROOT), "--model", "model.actual"], dst, env)
        require(replay == (dst/"REPORT-195.json").read_bytes(), "CP195 exact closed-edge report drift")
        require((dst/"model.actual").read_bytes() ==
                (dst/"MODEL-195.json").read_bytes(), "CP195 exact roots, affine intervals or gains drift")
    elif n == "194":
        name = "docs/symmetric-early-price-support.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP194 result document drift")
        registration = dst/"REGISTRATION-194.json"
        require(registration.read_bytes() ==
                (ROOT/"configs/symmetric-early-price-support.json").read_bytes(),
                "CP194 registration drift")
        replay = run([PY, "review194.py", str(ROOT), "--outcomes", "outcomes.actual"], dst, env)
        require(replay == (dst/"REPORT-194.json").read_bytes(), "CP194 exact report drift")
        require((dst/"outcomes.actual").read_bytes() ==
                (dst/"OUTCOMES-194.json").read_bytes(), "CP194 exact payoff or deviation certificate drift")
    elif n == "193":
        name = "docs/intermediate-wait-and-exit-support.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP193 result document drift")
        registration = dst/"REGISTRATION-193.json"
        require(registration.read_bytes() ==
                (ROOT/"configs/intermediate-wait-and-exit-support.json").read_bytes(),
                "CP193 registration drift")
        replay = run([PY, "review193.py", str(ROOT), "--intermediate", "intermediate.actual",
                      "--trace", "trace.actual"], dst, env)
        require(replay == (dst/"REPORT-193.json").read_bytes(), "CP193 exact report or full trace drift")
        require((dst/"intermediate.actual").read_bytes() ==
                (dst/"L-BANK-193.json").read_bytes(), "CP193 exact intermediate continuation drift")
    elif n == "192":
        name = "docs/final-bid-and-retirement-support.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP192 result document drift")
        registration = dst/"REGISTRATION-192.json"
        require(registration.read_bytes() ==
                (ROOT/"configs/final-bid-and-retirement-support.json").read_bytes(), "CP192 registration drift")
        replay = run([PY, "review192.py", str(ROOT), "--support", "support.actual",
                      "--physical", "bank.actual"], dst, env)
        require(replay == (dst/"REPORT-192.json").read_bytes(), "CP192 exact report drift")
        require((dst/"support.actual").read_bytes() ==
                (dst/"SUPPORT-192.json").read_bytes(), "CP192 exact supports and dispatch drift")
    elif n == "191":
        name = "docs/reduced-terminal-bank.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP191 result document drift")
        registration = dst/"REGISTRATION-191.json"
        require(registration.read_bytes() ==
                (ROOT/"configs/reduced-terminal-bank.json").read_bytes(), "CP191 registration drift")
        native = run([PY, "bank191.py", str(ROOT), "--bank", "bank191.actual"], dst, env)
        oracle = run([PY, "oracle191.py", str(ROOT), registration.name], dst, env)
        (dst/"native191.actual").write_bytes(native)
        (dst/"oracle191.actual").write_bytes(oracle)
        parity = run([PY, "reconcile191.py", "native191.actual", "oracle191.actual", "bank191.actual"], dst, env)
        require(parity == (dst/"REPORT-191.json").read_bytes(), "CP191 physical bank or reconciliation drift")
    elif n == "190":
        name = "docs/terminal-replay-equivalence.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP190 result document drift")
        registration = dst/"REGISTRATION-190.json"
        require(registration.read_bytes() ==
                (ROOT/"configs/terminal-replay-equivalence.json").read_bytes(), "CP190 registration drift")
        native = run([PY, "replay190.py", str(ROOT)], dst, env)
        oracle = run([PY, "oracle190.py", str(ROOT), registration.name], dst, env)
        (dst/"native190.actual").write_bytes(native)
        (dst/"oracle190.actual").write_bytes(oracle)
        require(native == (dst/"NATIVE-190.json").read_bytes(), "CP190 native diagnostic drift")
        require(oracle == (dst/"ORACLE-190.json").read_bytes(), "CP190 independent projection drift")
        parity = run([PY, "reconcile190.py", "native190.actual", "oracle190.actual"], dst, env)
        require(parity == (dst/"RECONCILE-190.json").read_bytes(), "CP190 reconciliation or budget drift")
    elif n == "189":
        name = "docs/prefix-preserving-witness-cover.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP189 result document drift")
        registration = dst/"REGISTRATION-189.json"
        require(registration.read_bytes() ==
                (ROOT/"configs/prefix-preserving-witness-cover.json").read_bytes(), "CP189 registration drift")
        native = run([PY, "cover189.py", str(ROOT)], dst, env)
        require(native == (dst/"COVER-189.json").read_bytes(), "CP189 candidate cover drift")
        (dst/"cover189.actual").write_bytes(native)
        oracle = run([PY, "oracle189.py", str(ROOT), registration.name, "cover189.actual"], dst, env)
        require(oracle == (dst/"ORACLE-189.json").read_bytes(), "CP189 analytical lower-bound or coverage drift")
        a, b = json.loads(native), json.loads(oracle)
        require(a["operations"] + b["operations"] <= json.loads(registration.read_bytes())["limits"]["explicit_operations"],
                "CP189 combined operation cap exceeded")
    elif n == "188":
        name = "docs/symmetric-early-quote-census.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP188 result document drift")
        require((dst/"REGISTRATION-188.json").read_bytes() ==
                (ROOT/"configs/symmetric-early-quote-census.json").read_bytes(), "CP188 registration drift")
        native = run([PY, "native188.py", str(ROOT)], dst, env)
        direct = run([PY, "direct188.py", str(ROOT), "REGISTRATION-188.json"], dst, env)
        (dst/"native188.actual").write_bytes(native)
        (dst/"direct188.actual").write_bytes(direct)
        parity = run([PY, "reconcile188.py", "native188.actual", "direct188.actual"], dst, env)
        require(parity == (dst/"RECONCILE-188.json").read_bytes(), "CP188 physical census or call-budget drift")
    elif n == "187":
        name = "docs/continuous-middle-seller-voluntary-entry.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP187 result document drift")
        require((dst/"REGISTRATION-187.json").read_bytes() ==
                (ROOT/"configs/continuous-middle-seller-voluntary-entry.json").read_bytes(),
                "CP187 registration drift")
        native = run([PY, "solve187.py", str(ROOT), "--trace", "trace187.actual",
                      "--bank", "bank187.actual"], dst, env)
        require(native == (dst/"REPORT-187.json").read_bytes(), "CP187 native arrangement receipt drift")
        require((dst/"trace187.actual").read_bytes() == (dst/"TRACE-187.json").read_bytes(),
                "CP187 exact arrangement trace drift")
        require(sha((dst/"bank187.actual").read_bytes()) == json.loads(native)["bank_sha256"],
                "CP187 regenerated bank drift")
        direct = run([PY, "polygon187.py", str(ROOT), "REGISTRATION-187.json"], dst, env)
        require(direct == (dst/"POLYGON-187.json").read_bytes(), "CP187 independent exact polygon replay drift")
        parity = run([PY, "reconcile187.py", "REPORT-187.json", "trace187.actual",
                      "bank187.actual", "POLYGON-187.json"], dst, env)
        require(parity == (dst/"RECONCILE-187.json").read_bytes(), "CP187 witness or budget drift")
    elif n == "186":
        name = "docs/middle-seller-voluntary-early-entry.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP186 result document drift")
        require((dst/"REGISTRATION-186.json").read_bytes() ==
                (ROOT/"configs/middle-seller-voluntary-entry.json").read_bytes(), "CP186 registration drift")
        require(run([PY, "direct186.py", "--feasibility"], dst, env) ==
                (dst/"DIRECT-CENSUS-186.json").read_bytes(), "CP186 no-award direct feasibility drift")
        wallet = run([PY, "direct186.py", "--registration", "REGISTRATION-186.json"], dst, env)
        require(wallet == (dst/"DIRECT-PHYSICAL-186.json").read_bytes(), "CP186 direct wallet replay drift")
        ledger = run([PY, "native186.py", str(ROOT), "--direct", "DIRECT-PHYSICAL-186.json"], dst, env)
        require(ledger == (dst/"NATIVE-PHYSICAL-186.json").read_bytes(), "CP186 native ledger replay drift")
        native = run([PY, "strategy186.py", str(ROOT), "DIRECT-PHYSICAL-186.json", "NATIVE-PHYSICAL-186.json"], dst, env)
        require(native == (dst/"REPORT-186.json").read_bytes(), "CP186 native full-plan replay drift")
        direct = run([PY, "strategy186_independent.py", str(ROOT), "REGISTRATION-186.json",
                      "DIRECT-PHYSICAL-186.json"], dst, env)
        require(direct == (dst/"DIRECT-STRATEGY-186.json").read_bytes(), "CP186 independent strategy replay drift")
        parity = run([PY, "reconcile186.py", "REPORT-186.json", "DIRECT-STRATEGY-186.json",
                      "NATIVE-PHYSICAL-186.json", "DIRECT-PHYSICAL-186.json"], dst, env)
        require(parity == (dst/"RECONCILE-186.json").read_bytes(), "CP186 combined budget or parity drift")
    elif n == "185":
        name = "docs/continuous-three-seller-early-support.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP185 result document drift")
        require((dst/"REGISTRATION-185.json").read_bytes() ==
                (ROOT/"configs/continuous-three-seller-early-support.json").read_bytes(), "CP185 registration drift")
        native = run([PY, "solve185.py", str(ROOT), "--trace", "trace185.actual",
                      "--bank", "bank185.actual"], dst, env)
        require(native == (dst/"REPORT-185.json").read_bytes(), "CP185 native arrangement receipt drift")
        require((dst/"trace185.actual").read_bytes() == (dst/"TRACE-185.json").read_bytes(),
                "CP185 exact arrangement trace drift")
        require(sha((dst/"bank185.actual").read_bytes()) == json.loads(native)["bank_sha256"],
                "CP185 regenerated bank drift")
        direct = run([PY, "polygon185.py", str(ROOT), "REGISTRATION-185.json"], dst, env)
        require(direct == (dst/"POLYGON-185.json").read_bytes(), "CP185 independent exact polygon replay drift")
        parity = run([PY, "reconcile185.py", "REPORT-185.json", "trace185.actual",
                      "bank185.actual", "POLYGON-185.json"], dst, env)
        require(parity == (dst/"RECONCILE-185.json").read_bytes(), "CP185 witness or budget drift")
    elif n == "184":
        name = "docs/three-seller-early-choice.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP184 result document drift")
        require((dst/"REGISTRATION-184.json").read_bytes() ==
                (ROOT/"configs/three-seller-early-choice.json").read_bytes(), "CP184 registration drift")
        require(run([PY, "direct184.py", "--registration", "REGISTRATION-184.json", "--feasibility"], dst, env) ==
                (dst/"CENSUS-184.json").read_bytes(), "CP184 independent preflight drift")
        wallet = run([PY, "direct184.py", "--registration", "REGISTRATION-184.json"], dst, env)
        require(wallet == (dst/"DIRECT-PHYSICAL-184.json").read_bytes(), "CP184 direct wallet replay drift")
        ledger = run([PY, "native184.py", str(ROOT), "--direct", "DIRECT-PHYSICAL-184.json"], dst, env)
        require(ledger == (dst/"NATIVE-PHYSICAL-184.json").read_bytes(), "CP184 native ledger replay drift")
        native = run([PY, "strategy184.py", str(ROOT), "DIRECT-PHYSICAL-184.json", "NATIVE-PHYSICAL-184.json"], dst, env)
        require(native == (dst/"REPORT-184.json").read_bytes(), "CP184 native full-plan replay drift")
        direct = run([PY, "strategy184_independent.py", str(ROOT), "REGISTRATION-184.json",
                      "DIRECT-PHYSICAL-184.json"], dst, env)
        require(direct == (dst/"DIRECT-STRATEGY-184.json").read_bytes(), "CP184 independent strategy replay drift")
        parity = run([PY, "reconcile184.py", "REPORT-184.json", "DIRECT-STRATEGY-184.json",
                      "NATIVE-PHYSICAL-184.json", "DIRECT-PHYSICAL-184.json"], dst, env)
        require(parity == (dst/"RECONCILE-184.json").read_bytes(), "CP184 combined budget or parity drift")
    elif n == "183":
        name = "docs/continuous-joint-early-support.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP183 result document drift")
        require((dst/"REGISTRATION-183.json").read_bytes() ==
                (ROOT/"configs/continuous-joint-early-support.json").read_bytes(), "CP183 registration drift")
        require(run([PY, "solve183.py", str(ROOT), "--trace", "trace183.actual",
                     "--bank", "bank183.actual"], dst, env) ==
                (dst/"REPORT-183.json").read_bytes(), "CP183 arrangement receipt drift")
        for actual, expected in (("trace183.actual", "TRACE-183.json"), ("bank183.actual", "BANK-183.json")):
            require((dst/actual).read_bytes() == (dst/expected).read_bytes(), "CP183 exact trace/bank drift")
        require(run([PY, "polygon183.py", str(ROOT), "--native", "bank183.actual"], dst, env) ==
                (dst/"POLYGON-183.json").read_bytes(), "CP183 independent polygon replay drift")
        native = json.loads((dst/"REPORT-183.json").read_bytes())
        direct = json.loads((dst/"POLYGON-183.json").read_bytes())
        require(native["native_calls"] == 0 and native["operations"] + direct["operations"] <= 2_000_000,
                "CP183 registered combined-operation budget exceeded")
    elif n == "182":
        name = "docs/third-seller-early-choice.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP182 result document drift")
        require((dst/"REGISTRATION-182.json").read_bytes() ==
                (ROOT/"configs/third-seller-early-choice.json").read_bytes(), "CP182 registration drift")
        require(run([PY, "wallet182.py", str(ROOT)], dst, env) ==
                (dst/"DIRECT-PHYSICAL-182.json").read_bytes(), "CP182 direct wallet replay drift")
        recorded = json.loads((dst/"REPORT-182.json").read_bytes())
        require(run([PY, "strategy182.py", str(ROOT), "DIRECT-PHYSICAL-182.json",
                     "--external-operations", str(recorded["operations"])], dst, env) ==
                (dst/"DIRECT-STRATEGY-182.json").read_bytes(), "CP182 independent strategy drift")
        require(run([PY, "entry182.py", str(ROOT), "DIRECT-PHYSICAL-182.json",
                     "DIRECT-STRATEGY-182.json"], dst, env) ==
                (dst/"REPORT-182.json").read_bytes(), "CP182 native/independent replay drift")
    elif n == "181":
        name = "docs/continuous-early-ranking.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP181 result document drift")
        require((dst/"REGISTRATION-181.json").read_bytes() ==
                (ROOT/"configs/continuous-early-ranking.json").read_bytes(), "CP181 registration drift")
        require(run([PY, "oracle181.py", str(ROOT), "--trace", "direct181.actual"], dst, env) ==
                (dst/"DIRECT-181.json").read_bytes(), "CP181 independent replay drift")
        require(run([PY, "close181.py", str(ROOT), "--trace", "native181.actual",
                     "--independent", "DIRECT-181.json"], dst, env) ==
                (dst/"REPORT-181.json").read_bytes(), "CP181 native replay drift")
        require((dst/"direct181.actual").read_bytes() == (dst/"native181.actual").read_bytes() ==
                (dst/"TRACE-181.json").read_bytes(), "CP181 whole exact certificate drift")
    elif n == "180":
        name = "docs/preaward-paid-extra.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP180 result document drift")
        require((dst/"REGISTRATION-180.json").read_bytes() ==
                (ROOT/"configs/preaward-paid-extra.json").read_bytes(), "CP180 registration drift")
        require(run([PY, "oracle180.py", str(ROOT)], dst, env) ==
                (dst/"DIRECT-180.json").read_bytes(), "CP180 direct replay drift")
        require(run([PY, "choice180.py", str(ROOT), "--independent", "DIRECT-180.json"], dst, env) ==
                (dst/"REPORT-180.json").read_bytes(), "CP180 native/independent replay drift")
    elif n == "179":
        name = "docs/joint-fee-funding-boundaries.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP179 result document drift")
        require((dst/"REGISTRATION-179.json").read_bytes() ==
                (ROOT/"configs/joint-fee-funding-boundaries.json").read_bytes(), "CP179 registration drift")
        require(run([PY, "oracle179.py", str(ROOT), "--physical"], dst, env) ==
                (dst/"DIRECT-PHYSICAL-179.json").read_bytes(), "CP179 direct physical drift")
        require(run([PY, "closure179.py", str(ROOT), "--independent-physical", "DIRECT-PHYSICAL-179.json",
                     "--replay-direct-strategy", "DIRECT-STRATEGY-179.json"], dst, env) ==
                (dst/"REPORT-179.json").read_bytes(), "CP179 native/independent replay drift")
    elif n == "178":
        name = "docs/quarter-unit-dry-exit-cost.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP178 result document drift")
        require((dst/"REGISTRATION-178.json").read_bytes() ==
                (ROOT/"configs/quarter-unit-dry-exit-cost.json").read_bytes(), "CP178 registration drift")
        require(run([PY, "oracle178.py", str(ROOT), "--physical"], dst, env) ==
                (dst/"DIRECT-PHYSICAL-178.json").read_bytes(), "CP178 direct physical drift")
        require(run([PY, "quarter178.py", str(ROOT), "--independent-physical", "DIRECT-PHYSICAL-178.json",
                     "--replay-direct-strategy", "DIRECT-STRATEGY-178.json"], dst, env) ==
                (dst/"REPORT-178.json").read_bytes(), "CP178 native/independent replay drift")
    elif n == "177":
        name = "docs/common-dry-exit-cost.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP177 result document drift")
        require((dst/"REGISTRATION-177.json").read_bytes() ==
                (ROOT/"configs/common-dry-exit-cost.json").read_bytes(), "CP177 registration drift")
        require(run([PY, "oracle177.py", str(ROOT), "--physical"], dst, env) ==
                (dst/"DIRECT-PHYSICAL-177.json").read_bytes(), "CP177 direct physical drift")
        require(run([PY, "fee177.py", str(ROOT), "--independent-physical", "DIRECT-PHYSICAL-177.json",
                     "--replay-direct-strategy", "DIRECT-STRATEGY-177.json"], dst, env) ==
                (dst/"REPORT-177.json").read_bytes(), "CP177 native/independent replay drift")
    elif n == "176":
        name = "docs/dry-third-seller-retirement.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP176 result document drift")
        require((dst/"REGISTRATION-176.json").read_bytes() ==
                (ROOT/"configs/dry-third-seller-retirement.json").read_bytes(), "CP176 registration drift")
        require(run([PY, "oracle176.py", str(ROOT), "--physical"], dst, env) ==
                (dst/"DIRECT-PHYSICAL-176.json").read_bytes(), "CP176 direct physical drift")
        require(run([PY, "dry176.py", str(ROOT), "--independent-physical", "DIRECT-PHYSICAL-176.json",
                     "--replay-direct-strategy", "DIRECT-STRATEGY-176.json"], dst, env) ==
                (dst/"REPORT-176.json").read_bytes(), "CP176 native/independent replay drift")
    elif n == "175":
        name = "docs/earlier-third-seller-exit.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP175 result document drift")
        require((dst/"REGISTRATION-175.json").read_bytes() ==
                (ROOT/"configs/earlier-third-seller-exit.json").read_bytes(), "CP175 registration drift")
        require(run([PY, "oracle175.py", str(ROOT), "--physical"], dst, env) ==
                (dst/"DIRECT-PHYSICAL-175.json").read_bytes(), "CP175 direct physical drift")
        require(run([PY, "exit175.py", str(ROOT), "--independent-physical", "DIRECT-PHYSICAL-175.json",
                     "--replay-direct-strategy", "DIRECT-STRATEGY-175.json"], dst, env) ==
                (dst/"REPORT-175.json").read_bytes(), "CP175 native/independent replay drift")
    elif n == "174":
        name = "docs/fourth-funded-settlement.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP174 result document drift")
        require((dst/"REGISTRATION-174.json").read_bytes() ==
                (ROOT/"configs/fourth-funded-settlement.json").read_bytes(), "CP174 registration drift")
        for args, frozen in (([], "DIRECT-PHYSICAL-174.json"), (["--strategy"], "DIRECT-STRATEGY-174.json")):
            require(run([PY, "oracle174.py", str(ROOT), *args], dst, env) ==
                    (dst/frozen).read_bytes(), f"CP174 {frozen} drift")
        require(run([PY, "settled174.py", str(ROOT), "--independent-physical",
                     "DIRECT-PHYSICAL-174.json", "--strategy", "DIRECT-STRATEGY-174.json",
                     "--witness", "replayed-witness-174.jsonl"], dst, env) ==
                (dst/"REPORT-174.json").read_bytes(), "CP174 verified settlement/support drift")
        require((dst/"replayed-witness-174.jsonl").read_bytes() ==
                (dst/"WITNESS-174.jsonl").read_bytes(), "CP174 witness drift")
    if n == "173":
        name = "docs/fourth-funded-offer-census.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP173 census document drift")
        require((dst/"REGISTRATION-173.json").read_bytes() ==
                (ROOT/"configs/fourth-funded-offer-census.json").read_bytes(), "CP173 registration drift")
        for script, frozen in (("census173.py", "CENSUS-173.json"), ("oracle173.py", "ORACLE-173.json")):
            require(run([PY, script, str(ROOT)], dst, env) == (dst/frozen).read_bytes(),
                    f"CP173 {frozen} drift")
    if n == "172":
        name = "docs/named-payee-wallets.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP172 result document drift")
        require((dst/"REGISTRATION-172.json").read_bytes() ==
                (ROOT/"configs/named-payee-wallets.json").read_bytes(), "CP172 registration drift")
        for args, frozen in ((["payee172.py", str(ROOT), "--trace", "replayed-172.jsonl"],
                               "REPORT-172.json"),
                             (["oracle172.py", str(ROOT)], "ORACLE-172.json")):
            require(run([PY, *args], dst, env) == (dst/frozen).read_bytes(),
                    f"CP172 {frozen} replay drift")
        require((dst/"replayed-172.jsonl").read_bytes() == (dst/"TRACE-172.jsonl").read_bytes(),
                "CP172 complete dated choices drift")
    if n == "171":
        name = "docs/voluntary-dry-retirement.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP171 result document drift")
        require((dst/"REGISTRATION-171.json").read_bytes() ==
                (ROOT/"configs/voluntary-dry-retirement.json").read_bytes(), "CP171 registration drift")
        require(run([PY, "dry171.py", str(ROOT), "--trace", "replayed-171.jsonl"], dst, env) ==
                (dst/"REPORT-171.json").read_bytes(), "CP171 native report drift")
        require((dst/"replayed-171.jsonl").read_bytes() == (dst/"TRACE-171.jsonl").read_bytes(),
                "CP171 new physical rows or exact dated variants drift")
        oracle = run([PY, "oracle171.py", str(ROOT)], dst, env)
        require(sha(oracle) == (dst/"ORACLE-171.sha256").read_text().strip(),
                "CP171 full independent replay drift")
        (dst/"ORACLE-171.json").write_bytes(oracle)
        projection = run([PY, "-c",
                          "import runpy,sys; f=open('ORACLE-171.json'); sys.stdin=f; "
                          "runpy.run_path('compact_dated171.py', run_name='__main__')"], dst, env)
        require(projection == (dst/"DATED-171.json").read_bytes(), "CP171 independent dated receipt drift")
    if n == "170":
        name = "docs/terminal-retained-cash.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP170 result document drift")
        require((dst/"REGISTRATION-170.json").read_bytes() ==
                (ROOT/"configs/terminal-retained-cash.json").read_bytes(), "CP170 registration drift")
        for args, frozen in ((["cash170.py", str(ROOT), "--trace", "replayed-170.jsonl"], "REPORT-170.json"),
                             (["oracle170.py", str(ROOT)], "ORACLE-170.json")):
            require(run([PY, *args], dst, env) == (dst/frozen).read_bytes(),
                    f"CP170 {frozen} replay drift")
        require((dst/"replayed-170.jsonl").read_bytes() == (dst/"TRACE-170.jsonl").read_bytes(),
                "CP170 literal choices and wallet references drift")
    if n == "169":
        name = "docs/response-aware-waiting.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP169 result document drift")
        require((dst/"REGISTRATION-169.json").read_bytes() ==
                (ROOT/"configs/response-aware-waiting.json").read_bytes(), "CP169 registration drift")
        for args, frozen in ((["wait169.py", str(ROOT), "--trace", "replayed-169.jsonl",
                               "--projection", "replayed-169-projection.json"], "REPORT-169.json"),
                             (["oracle169.py", str(ROOT)], "ORACLE-169.json")):
            require(run([PY, *args], dst, env) == (dst/frozen).read_bytes(),
                    f"CP169 {frozen} replay drift")
        for actual, expected in (("replayed-169.jsonl", "TRACE-169.jsonl"),
                                 ("replayed-169-projection.json", "PROJECTION-169.json")):
            require((dst/actual).read_bytes() == (dst/expected).read_bytes(),
                    f"CP169 {expected} replay drift")
    if n == "168":
        name = "docs/final-fresh-bid-response.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP168 result document drift")
        registration = (dst/"REGISTRATION-168.json").read_bytes()
        require(registration == (ROOT/"configs/final-fresh-bid-response.json").read_bytes(),
                "CP168 registration drift")
        pins = json.loads(registration)
        for prior, files in (("165", ("demand165.py", "oracle165.py", "REGISTRATION-165.json")),
                             ("166", ("cutoffs166.py", "REGISTRATION-166.json"))):
            item = pins["cp"+prior]
            parent = item["archive"]
            require(parent == Path(parent).name and parent.endswith(".zip"), "CP168 invalid parent")
            parent_path = HERE/"archives"/parent
            require(sha(parent_path.read_bytes()) == item["sha256"], "CP168 parent drift")
            with ZipFile(parent_path) as z:
                for name in files:
                    payload = z.read(name)
                    require(sha(payload) == item["native"][name], f"CP168 {name} drift")
                    (dst/name).write_bytes(payload)
        for args, frozen in ((["fresh168.py", str(ROOT), "demand165.py", "cutoffs166.py",
                               "--trace", "replayed-168.jsonl", "--tickets", "replayed-tickets-168.jsonl"],
                              "REPORT-168.json"), (["oracle168.py", "oracle165.py"], "ORACLE-168.json")):
            require(run([PY, *args], dst, env) == (dst/frozen).read_bytes(), f"CP168 {frozen} replay drift")
        for actual, expected in (("replayed-168.jsonl", "TRACE-168.jsonl"),
                                 ("replayed-tickets-168.jsonl", "TICKETS-168.jsonl")):
            require((dst/actual).read_bytes() == (dst/expected).read_bytes(),
                    f"CP168 {expected} replay drift")
    if n == "167":
        name = "docs/early-support-funding-intervals.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP167 result document drift")
        registration = (dst/"REGISTRATION-167.json").read_bytes()
        require(registration == (ROOT/"configs/early-support-funding-intervals.json").read_bytes(),
                "CP167 registration drift")
        pins = json.loads(registration)
        sources = {}
        for prior, files in (("165", ("demand165.py", "oracle165.py", "REGISTRATION-165.json")),
                             ("166", ("cutoffs166.py", "REGISTRATION-166.json"))):
            item = pins["cp"+prior]
            parent = item["archive"]
            require(parent == Path(parent).name and parent.endswith(".zip"), "CP167 invalid parent")
            parent_path = sources[prior] = HERE/"archives"/parent
            require(sha(parent_path.read_bytes()) == item["sha256"], "CP167 parent drift")
            with ZipFile(parent_path) as z:
                for name in files:
                    payload = z.read(name)
                    require(sha(payload) == item["native"][name], f"CP167 {name} drift")
                    (dst/name).write_bytes(payload)
        for args, frozen in ((["early167.py", str(ROOT), "demand165.py", "cutoffs166.py",
                               "--trace", "replayed-167.jsonl"], "REPORT-167.json"),
                             (["oracle167.py", "oracle165.py", "--prior165", str(sources["165"])],
                              "ORACLE-167.json")):
            require(run([PY, *args], dst, env) == (dst/frozen).read_bytes(), f"CP167 {frozen} replay drift")
        require((dst/"replayed-167.jsonl").read_bytes() == (dst/"TRACE-167.jsonl").read_bytes(),
                "CP167 literal affine trace drift")
    if n == "166":
        name = "docs/local-funding-cutoffs.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP166 result document drift")
        registration = (dst/"REGISTRATION-166.json").read_bytes()
        require(registration == (ROOT/"configs/local-funding-cutoffs.json").read_bytes(),
                "CP166 registration drift")
        item = json.loads(registration)["cp165"]
        parent, checksum = item["archive"], item["sha256"]
        require(parent == Path(parent).name and parent.endswith(".zip"), "CP166 invalid parent")
        parent_path = HERE/"archives"/parent
        require(sha(parent_path.read_bytes()) == checksum, "CP166 parent drift")
        with ZipFile(parent_path) as z:
            for name in ("demand165.py", "oracle165.py", "REGISTRATION-165.json"):
                payload = z.read(name)
                require(sha(payload) == item["native"][name], f"CP166 {name} drift")
                (dst/name).write_bytes(payload)
        for args, frozen in ((["cutoffs166.py", str(ROOT), "demand165.py", "--trace", "replayed-166.jsonl"],
                              "REPORT-166.json"), (["oracle166.py", "oracle165.py"], "ORACLE-166.json")):
            require(run([PY, *args], dst, env) == (dst/frozen).read_bytes(), f"CP166 {frozen} replay drift")
        require((dst/"replayed-166.jsonl").read_bytes() == (dst/"TRACE-166.jsonl").read_bytes(),
                "CP166 literal wallet trace drift")
    if n == "165":
        name = "docs/h5-funding-probability.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP165 result document drift")
        registration = (dst/"REGISTRATION-165.json").read_bytes()
        require(registration == (ROOT/"configs/h5-funding-probability.json").read_bytes(),
                "CP165 registration drift")
        item = json.loads(registration)["pins"]["164"]
        parent, checksum = item["archive"], item["sha256"]
        require(parent == Path(parent).name and parent.endswith(".zip"), "CP165 invalid parent")
        parent_path = HERE/"archives"/parent
        require(sha(parent_path.read_bytes()) == checksum, "CP165 parent drift")
        with ZipFile(parent_path) as z:
            (dst/"prior-oracle-164.json").write_bytes(z.read("ORACLE-164.json"))
        for args, frozen in ((["demand165.py", str(ROOT), "--trace", "replayed-trace.jsonl"],
                              "REPORT-165.json"),
                             (["oracle165.py", "--prior164", "prior-oracle-164.json"],
                              "ORACLE-165.json")):
            require(run([PY, *args], dst, env) == (dst/frozen).read_bytes(),
                    f"CP165 {frozen} replay drift")
        require((dst/"replayed-trace.jsonl").read_bytes() == (dst/"TRACE-165.jsonl").read_bytes(),
                "CP165 literal conditional trace drift")
    if n == "164":
        name = "docs/early-late-quote-interaction.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP164 result document drift")
        registration = (dst/"REGISTRATION-164.json").read_bytes()
        require(registration == (ROOT/"configs/early-late-quote-interaction.json").read_bytes(),
                "CP164 registration drift")
        for prior, item in json.loads(registration)["pins"].items():
            parent, checksum = item["archive"], item["sha256"]
            require(prior in ("161", "162", "163") and parent == Path(parent).name
                    and parent.endswith(".zip"), "CP164 invalid prior")
            parent_path = HERE/"archives"/parent
            require(sha(parent_path.read_bytes()) == checksum, "CP164 prior drift")
            with ZipFile(parent_path) as z:
                work = dst/"prior"/f"cp{prior}"
                work.mkdir(parents=True)
                name = f"ORACLE-{prior}.json"
                (work/name).write_bytes(z.read(name))
        for args, frozen in ((["interaction164.py", str(ROOT), "--trace", "replayed-tickets.jsonl"],
                              "REPORT-164.json"),
                             (["oracle164.py", "--prior-dir", "prior"],
                              "ORACLE-164.json")):
            require(run([PY, *args], dst, env) == (dst/frozen).read_bytes(),
                    f"CP164 {frozen} replay drift")
        require((dst/"replayed-tickets.jsonl").read_bytes() == (dst/"TICKETS-164.jsonl").read_bytes(),
                "CP164 literal ticket trace drift")
    if n == "163":
        name = "docs/h5-held-fresh-quote.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP163 result document drift")
        registration = (dst/"REGISTRATION-163.json").read_bytes()
        require(registration == (ROOT/"configs/h5-held-fresh-quote.json").read_bytes(),
                "CP163 registration drift")
        parent, checksum = json.loads(registration)["cp162_archive"]
        require(parent == Path(parent).name and parent.endswith(".zip"), "CP163 invalid parent")
        parent_path = HERE/"archives"/parent
        require(sha(parent_path.read_bytes()) == checksum, "CP163 parent drift")
        with ZipFile(parent_path) as z:
            (dst/"prior-oracle-162.json").write_bytes(z.read("ORACLE-162.json"))
        for args, frozen in ((["final163.py", str(ROOT), "--trace", "replayed-tickets.jsonl"],
                              "REPORT-163.json"),
                             (["oracle163.py", "--prior162", "prior-oracle-162.json"],
                              "ORACLE-163.json")):
            require(run([PY, *args], dst, env) == (dst/frozen).read_bytes(),
                    f"CP163 {frozen} replay drift")
        require((dst/"replayed-tickets.jsonl").read_bytes() == (dst/"TICKETS-163.jsonl").read_bytes(),
                "CP163 literal ticket trace drift")
    if n == "162":
        name = "docs/h3-held-fresh-quote.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP162 result document drift")
        registration = (dst/"REGISTRATION-162.json").read_bytes()
        require(registration == (ROOT/"configs/h3-held-fresh-quote.json").read_bytes(),
                "CP162 registration drift")
        parent, checksum = json.loads(registration)["cp161_archive"]
        require(parent == Path(parent).name and parent.endswith(".zip"), "CP162 invalid parent")
        parent_path = HERE/"archives"/parent
        require(sha(parent_path.read_bytes()) == checksum, "CP162 parent drift")
        with ZipFile(parent_path) as z:
            (dst/"prior-oracle-161.json").write_bytes(z.read("ORACLE-161.json"))
        for args, frozen in ((["premium162.py", str(ROOT), "--trace", "replayed-tickets.jsonl"],
                              "REPORT-162.json"),
                             (["oracle162.py", "--prior161", "prior-oracle-161.json", "--audit"],
                              "ORACLE-162.json")):
            require(run([PY, *args], dst, env) == (dst/frozen).read_bytes(),
                    f"CP162 {frozen} replay drift")
        require((dst/"replayed-tickets.jsonl").read_bytes() == (dst/"TICKETS-162.jsonl").read_bytes(),
                "CP162 literal ticket trace drift")
    if n == "161":
        name = "docs/h3-paid-extra.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP161 result document drift")
        registration = (dst/"REGISTRATION-161.json").read_bytes()
        require(registration == (ROOT/"configs/h3-paid-extra.json").read_bytes(),
                "CP161 registration drift")
        parent, digest = json.loads(registration)["cp160_archive"]
        require(parent == Path(parent).name and parent.endswith(".zip"), "CP161 invalid parent")
        parent_path = HERE/"archives"/parent
        require(sha(parent_path.read_bytes()) == digest, "CP161 parent drift")
        with ZipFile(parent_path) as z:
            (dst/"prior-oracle-160.json").write_bytes(z.read("ORACLE-160.json"))
        for args, frozen in ((["extra161.py", str(ROOT), "--trace", "replayed-tickets.jsonl"],
                              "REPORT-161.json"),
                             (["oracle161.py", "--prior160", "prior-oracle-160.json"],
                              "ORACLE-161.json")):
            require(run([PY, *args], dst, env) == (dst/frozen).read_bytes(),
                    f"CP161 {frozen} replay drift")
        require((dst/"replayed-tickets.jsonl").read_bytes() == (dst/"TICKETS-161.jsonl").read_bytes(),
                "CP161 literal ticket trace drift")
    if n == "160":
        name = "docs/joint-h3-bid-or-wait.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP160 result document drift")
        registration = (dst/"REGISTRATION-160.json").read_bytes()
        require(registration == (ROOT/"configs/joint-h3-bid-or-wait.json").read_bytes(),
                "CP160 registration drift")
        parent, digest = json.loads(registration)["cp159_archive"]
        require(parent == Path(parent).name and parent.endswith(".zip"), "CP160 invalid parent")
        parent_path = HERE/"archives"/parent
        require(sha(parent_path.read_bytes()) == digest, "CP160 parent drift")
        with ZipFile(parent_path) as z:
            anchor, anchor_digest = json.loads(z.read("REGISTRATION-159.json"))["cp158_archive"]
            (dst/"prior-oracle-159.json").write_bytes(z.read("ORACLE-159.json"))
        require(anchor == Path(anchor).name and anchor.endswith(".zip"), "CP160 invalid anchor")
        anchor_path = HERE/"archives"/anchor
        require(sha(anchor_path.read_bytes()) == anchor_digest, "CP160 independent anchor drift")
        with ZipFile(anchor_path) as z:
            (dst/"prior-oracle-158.json").write_bytes(z.read("ORACLE-158.json"))
        for args, frozen in ((["joint160.py", str(ROOT), "--trace", "replayed-tickets.jsonl"],
                              "REPORT-160.json"),
                             (["oracle160.py", "--prior158", "prior-oracle-158.json",
                               "--prior159", "prior-oracle-159.json"], "ORACLE-160.json")):
            require(run([PY, *args], dst, env) == (dst/frozen).read_bytes(),
                    f"CP160 {frozen} replay drift")
        require((dst/"replayed-tickets.jsonl").read_bytes() == (dst/"TICKETS-160.jsonl").read_bytes(),
                "CP160 literal ticket trace drift")
    if n == "159":
        name = "docs/h3-kit-at-risk.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP159 result document drift")
        registration = (dst/"REGISTRATION-159.json").read_bytes()
        require(registration == (ROOT/"configs/h3-kit-at-risk.json").read_bytes(), "CP159 registration drift")
        parent, digest = json.loads(registration)["cp158_archive"]
        require(parent == Path(parent).name and parent.endswith(".zip"), "CP159 invalid parent")
        parent_path = HERE/"archives"/parent
        require(sha(parent_path.read_bytes()) == digest, "CP159 parent drift")
        with ZipFile(parent_path) as z:
            anchor, anchor_digest = json.loads(z.read("REGISTRATION-158.json"))["cp157_archive"]
        require(anchor == Path(anchor).name and anchor.endswith(".zip"), "CP159 invalid anchor")
        anchor_path = HERE/"archives"/anchor
        require(sha(anchor_path.read_bytes()) == anchor_digest, "CP159 independent anchor drift")
        with ZipFile(anchor_path) as z:
            (dst/"parent-oracle-157.json").write_bytes(z.read("ORACLE-157.json"))
        for args, frozen in ((["kit159.py", str(ROOT), "--trace", "replayed-tickets.jsonl"],
                              "REPORT-159.json"),
                             (["oracle159.py", "--parent", "parent-oracle-157.json"], "ORACLE-159.json")):
            require(run([PY, *args], dst, env) == (dst/frozen).read_bytes(),
                    f"CP159 {frozen} replay drift")
        require((dst/"replayed-tickets.jsonl").read_bytes() == (dst/"TICKETS-159.jsonl").read_bytes(),
                "CP159 literal ticket trace drift")
    if n == "158":
        name = "docs/h3-bid-or-wait.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP158 result document drift")
        registration = (dst/"REGISTRATION-158.json").read_bytes()
        require(registration == (ROOT/"configs/h3-bid-or-wait.json").read_bytes(),
                "CP158 registration drift")
        parent, digest = json.loads(registration)["cp157_archive"]
        require(parent == Path(parent).name and parent.endswith(".zip"), "CP158 invalid parent")
        parent_path = HERE/"archives"/parent
        require(sha(parent_path.read_bytes()) == digest, "CP158 independent parent drift")
        with ZipFile(parent_path) as z:
            (dst/"parent-oracle-157.json").write_bytes(z.read("ORACLE-157.json"))
        for args, frozen in ((["deviation158.py", str(ROOT), "--trace", "replayed-tickets.jsonl"],
                              "REPORT-158.json"),
                             (["oracle158.py", "--parent", "parent-oracle-157.json"], "ORACLE-158.json")):
            require(run([PY, *args], dst, env) == (dst/frozen).read_bytes(),
                    f"CP158 {frozen} replay drift")
        require((dst/"replayed-tickets.jsonl").read_bytes() == (dst/"TICKETS-158.jsonl").read_bytes(),
                "CP158 literal ticket trace drift")
    if n == "157":
        name = "docs/three-paid-tickets.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP157 result document drift")
        require((dst/"REGISTRATION-157.json").read_bytes() ==
                (ROOT/"configs/three-paid-tickets.json").read_bytes(), "CP157 registration drift")
        for args, frozen in ((["tickets157.py", str(ROOT), "--trace", "replayed-tickets.jsonl"],
                              "REPORT-157.json"),
                             (["oracle157.py"], "ORACLE-157.json")):
            require(run([PY, *args], dst, env) == (dst/frozen).read_bytes(),
                    f"CP157 {frozen} replay drift")
        require((dst/"replayed-tickets.jsonl").read_bytes() == (dst/"TICKETS-157.jsonl").read_bytes(),
                "CP157 literal ticket trace drift")
    if n == "156":
        name = "docs/paid-recipient-waiting.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP156 result document drift")
        require((dst/"REGISTRATION-156.json").read_bytes() ==
                (ROOT/"configs/paid-recipient-waiting.json").read_bytes(), "CP156 registration drift")
        for args, frozen in ((["recipient156.py", str(ROOT), "--trace", "replayed-tickets.jsonl"],
                              "REPORT-156.json"),
                             (["oracle156.py"], "ORACLE-156.json")):
            require(run([PY, *args], dst, env) == (dst/frozen).read_bytes(),
                    f"CP156 {frozen} replay drift")
        require((dst/"replayed-tickets.jsonl").read_bytes() == (dst/"TICKETS-156.jsonl").read_bytes(),
                "CP156 literal ticket trace drift")
    if n == "155":
        name = "docs/pre-demand-waiting.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP155 result document drift")
        require((dst/"REGISTRATION-155.json").read_bytes() ==
                (ROOT/"configs/pre-demand-waiting.json").read_bytes(), "CP155 registration drift")
        for args, frozen in ((["wait155.py", str(ROOT), "--trace", "replayed-tickets.jsonl"],
                              "REPORT-155.json"),
                             (["oracle155.py"], "ORACLE-155.json")):
            require(run([PY, *args], dst, env) == (dst/frozen).read_bytes(),
                    f"CP155 {frozen} replay drift")
        require((dst/"replayed-tickets.jsonl").read_bytes() == (dst/"TICKETS-155.jsonl").read_bytes(),
                "CP155 literal ticket trace drift")
    if n == "154":
        name = "docs/shared-h5-award.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP154 result document drift")
        require((dst/"REGISTRATION-154.json").read_bytes() ==
                (ROOT/"configs/shared-h5-award.json").read_bytes(), "CP154 registration drift")
        for args, frozen in ((["shared154.py", str(ROOT), "--trace", "replayed-tickets.jsonl"],
                              "REPORT-154.json"),
                             (["oracle154.py"], "ORACLE-154.json")):
            require(run([PY, *args], dst, env) == (dst/frozen).read_bytes(),
                    f"CP154 {frozen} replay drift")
        require((dst/"replayed-tickets.jsonl").read_bytes() == (dst/"TICKETS-154.jsonl").read_bytes(),
                "CP154 literal ticket trace drift")
    if n == "153":
        name = "docs/joint-entry-cash-response.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP153 result document drift")
        require((dst/"REGISTRATION-153.json").read_bytes() ==
                (ROOT/"configs/joint-entry-cash-response.json").read_bytes(), "CP153 registration drift")
        env = env | {"CP153_CHECKOUT": str(ROOT)}
        for args, frozen in ((["joint153.py", str(ROOT)], "REPORT-153.json"),
                             (["oracle153.py"], "ORACLE-153.json")):
            require(run([PY, *args], dst, env) == (dst/frozen).read_bytes(),
                    f"CP153 {frozen} replay drift")
    if n == "152":
        name = "docs/early-purpose-reoptimization.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP152 result document drift")
        require((dst/"REGISTRATION-152.json").read_bytes() ==
                (ROOT/"configs/early-purpose-reoptimization.json").read_bytes(), "CP152 registration drift")
        env = env | {"CP152_CHECKOUT": str(ROOT)}
        for args, frozen in ((["reopt152.py", str(ROOT), "--trace", "replayed-tickets.jsonl"],
                              "REPORT-152.json"), (["oracle152.py"], "ORACLE-152.json")):
            require(run([PY, *args], dst, env) == (dst/frozen).read_bytes(),
                    f"CP152 {frozen} replay drift")
        require((dst/"replayed-tickets.jsonl").read_bytes() == (dst/"TICKETS-152.jsonl").read_bytes(),
                "CP152 literal ticket trace drift")
    if n == "151":
        name = "docs/uncertain-tender-payout.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP151 result document drift")
        require((dst/"REGISTRATION-151.json").read_bytes() ==
                (ROOT/"configs/uncertain-tender-payout.json").read_bytes(), "CP151 registration drift")
        env = env | {"CP151_CHECKOUT": str(ROOT)}
        for args, frozen in ((["uncertainty151.py", str(ROOT)], "REPORT-151.json"),
                             (["oracle151.py"], "ORACLE-151.json")):
            require(run([PY, *args], dst, env) == (dst/frozen).read_bytes(),
                    f"CP151 {frozen} replay drift")
    if n == "150":
        name = "docs/next-funded-tender.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP150 result document drift")
        require((dst/"REGISTRATION-150.json").read_bytes() ==
                (ROOT/"configs/next-funded-tender.json").read_bytes(), "CP150 registration drift")
        env = env | {"CP150_CHECKOUT": str(ROOT)}
        for args, frozen in ((["tender150.py", str(ROOT), "--trace", "replayed-tickets.jsonl"],
                              "REPORT-150.json"), (["oracle150.py"], "ORACLE-150.json")):
            require(run([PY, *args], dst, env) == (dst/frozen).read_bytes(),
                    f"CP150 {frozen} replay drift")
        require((dst/"replayed-tickets.jsonl").read_bytes() == (dst/"TICKETS-150.jsonl").read_bytes(),
                "CP150 literal ticket trace drift")
    if n == "149":
        name = "docs/h3-mutual-response.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP149 result document drift")
        require((dst/"REGISTRATION-149.json").read_bytes() ==
                (ROOT/"configs/h3-mutual-response.json").read_bytes(), "CP149 registration drift")
        env = env | {"CP149_CHECKOUT": str(ROOT)}
        for args, frozen in ((["mutual149.py", str(ROOT), "--trace", "replayed-tickets.jsonl"],
                              "REPORT-149.json"), (["oracle149.py"], "ORACLE-149.json")):
            require(run([PY, *args], dst, env) == (dst/frozen).read_bytes(),
                    f"CP149 {frozen} replay drift")
        require((dst/"replayed-tickets.jsonl").read_bytes() == (dst/"TICKETS-149.jsonl").read_bytes(),
                "CP149 literal ticket trace drift")
    if n == "148":
        name = "docs/h3-founder-response.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP148 result document drift")
        require((dst/"REGISTRATION-148.json").read_bytes() ==
                (ROOT/"configs/h3-founder-response.json").read_bytes(), "CP148 registration drift")
        env = env | {"CP148_CHECKOUT": str(ROOT)}
        for args, frozen in ((["founder148.py", str(ROOT), "--trace", "replayed-tickets.jsonl"],
                              "REPORT-148.json"), (["oracle148.py"], "ORACLE-148.json")):
            require(run([PY, *args], dst, env) == (dst/frozen).read_bytes(),
                    f"CP148 {frozen} replay drift")
        require((dst/"replayed-tickets.jsonl").read_bytes() == (dst/"TICKETS-148.jsonl").read_bytes(),
                "CP148 literal ticket trace drift")
    if n == "147":
        name = "docs/h3-return-reversal.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP147 result document drift")
        require((dst/"REGISTRATION-147.json").read_bytes() ==
                (ROOT/"configs/h3-return-reversal.json").read_bytes(), "CP147 registration drift")
        env = env | {"CP147_CHECKOUT": str(ROOT)}
        for args, frozen in ((["return147.py", str(ROOT)], "REPORT-147.json"),
                             (["oracle147.py"], "ORACLE-147.json")):
            require(run([PY, *args], dst, env) == (dst/frozen).read_bytes(),
                    f"CP147 {frozen} replay drift")
    if n == "146":
        name = "docs/incumbent-reentry-incentive.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP146 result document drift")
        require((dst/"REGISTRATION-146.json").read_bytes() ==
                (ROOT/"configs/incumbent-reentry-incentive.json").read_bytes(), "CP146 registration drift")
        env = env | {"CP146_CHECKOUT": str(ROOT)}
        for args, frozen in ((["reentry146.py", str(ROOT)], "REPORT-146.json"),
                             (["oracle146.py"], "ORACLE-146.json")):
            require(run([PY, *args], dst, env) == (dst/frozen).read_bytes(),
                    f"CP146 {frozen} replay drift")
    if n == "145":
        name = "docs/h1-continuation-coupling.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP145 result document drift")
        require((dst/"REGISTRATION-145.json").read_bytes() ==
                (ROOT/"configs/h1-continuation-coupling.json").read_bytes(), "CP145 registration drift")
        env = env | {"CP145_CHECKOUT": str(ROOT)}
        for args, frozen in ((["couple145.py", str(ROOT)], "REPORT-145.json"),
                             (["oracle145.py"], "ORACLE.json")):
            require(run([PY, *args], dst, env) == (dst/frozen).read_bytes(),
                    f"CP145 {frozen} replay drift")
    if n == "144":
        name = "docs/h1-premium-offer-screen.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP144 result document drift")
        require((dst/"REGISTRATION-144.json").read_bytes() ==
                (ROOT/"configs/h1-premium-offer-screen.json").read_bytes(), "CP144 registration drift")
        run([PY, "-m", "unittest", "-v", "test_screen144.py"], dst, env)
        for args, frozen in ((["screen144.py"], "REPORT-144.json"),
                             (["oracle144.py"], "ORACLE.json"),
                             (["check_ledger144.py", str(ROOT)], "LEDGER-144.json")):
            require(run([PY, *args], dst, env) == (dst/frozen).read_bytes(),
                    f"CP144 {frozen} replay drift")
    if n == "143":
        name = "docs/premium-phase-exit-timing.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP143 result document drift")
        require((dst/"REGISTRATION-143.json").read_bytes() ==
                (ROOT/"configs/premium-phase-exit-timing.json").read_bytes(), "CP143 registration drift")
        run([PY, "-m", "unittest", "-v", "test_premium143.py"], dst, env)
        actual = run([PY, "timing143.py"], dst, env)
        oracle = run([PY, "oracle143.py", "--lock", "REGISTRATION-143.json",
                      "--parent-lock", "CP142-lock.json", "--parent-oracle", "CP142-oracle.json"], dst, env)
        ledger = run([PY, "check_ledger143.py", str(ROOT)], dst, env)
        require(actual == (dst/"REPORT-143.json").read_bytes(), "CP143 timing report drift")
        require(oracle == (dst/"ORACLE.json").read_bytes(), "CP143 independent oracle drift")
        require(ledger == (dst/"LEDGER-143.json").read_bytes(), "CP143 ledger projection drift")
        run([PY, "compare143.py", str(ROOT)], dst, env)
    if n == "142":
        name = "docs/floor-offer-exit-timing.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP142 result document drift")
        require((dst/"REGISTRATION.json").read_bytes() ==
                (ROOT/"configs/floor-offer-exit-timing.json").read_bytes(), "CP142 registration drift")
        run([PY, "-m", "unittest", "-v", "test_timing142.py"], dst, env)
        actual = run([PY, "timing142.py"], dst, env)
        oracle = run([PY, "oracle142.py", "--lock", "REGISTRATION.json"], dst, env)
        ledger = run([PY, "check_ledger142.py", str(ROOT)], dst, env)
        require(actual == (dst/"REPORT.json").read_bytes(), "CP142 timing report drift")
        require(oracle == (dst/"ORACLE.json").read_bytes(), "CP142 independent oracle drift")
        require(ledger == (dst/"LEDGER-CHECK.json").read_bytes(), "CP142 ledger projection drift")
        run([PY, "compare142.py"], dst, env)
    if n == "141":
        name = "docs/progress-finance-observation.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP141 result document drift")
        run([PY, "-m", "unittest", "-v", "test_receipt141.py"], dst, env)
        actual = run([PY, "receipt141.py"], dst, env)
        require(actual == (dst/"REPORT.json").read_bytes(), "CP141 synthetic receipt drift")
    if n == "140":
        name = "docs/continuing-tender-owner-cash.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP140 result document drift")
        require((dst/"CP139-LOCK.json").read_bytes() ==
                (ROOT/"configs/continuing-tender-owner-cash.json").read_bytes(), "CP140 registration drift")
        run([PY, "-m", "unittest", "-v", "test_cash140.py"], dst, env)
        run([PY, "cash140.py", "--root", str(ROOT), "--out-dir", "primary-replay"], dst, env)
        receipt = run([PY, "oracle140.py", "--root", str(ROOT), "--out-dir", "oracle-replay"], dst, env)
        require(receipt == (dst/"ORACLE.txt").read_bytes(), "CP140 independent receipt differs")
        for member in ("REPORT.json", "CP140-CELLS.bin", "RAW-RANKS.bin"):
            require((dst/"primary-replay"/member).read_bytes() == (dst/member).read_bytes(),
                    "CP140 production replay differs: " + member)
        for actual, expected in (("ORACLE-CELLS.bin", "CP140-CELLS.bin"),
                                 ("ORACLE-RANKS.bin", "RAW-RANKS.bin"),
                                 ("ORACLE-SUMMARY.json", "ORACLE-SUMMARY.json")):
            require((dst/"oracle-replay"/actual).read_bytes() == (dst/expected).read_bytes(),
                    "CP140 independent replay differs: " + expected)
    if n == "138":
        name = "docs/continuing-tender-late-response.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP138 result document drift")
        require((dst/"CP137-LOCK.json").read_bytes() ==
                (ROOT/"configs/continuing-tender-late-response.json").read_bytes(),
                "CP138 registration drift")
        run([PY, "response138.py", "--root", str(ROOT), "--out-dir", "primary-replay"], dst, env)
        oracle = run([PY, "oracle138.py", "--root", str(ROOT), "--out-dir", "oracle-replay"], dst, env)
        require(oracle == (dst/"ORACLE.txt").read_bytes(), "CP138 arithmetic oracle receipt differs")
        for member in ("REPORT.json", "CELLS.bin", "RAW-RANKS.bin"):
            require((dst/"primary-replay"/member).read_bytes() == (dst/member).read_bytes(),
                    "CP138 literal replay differs: " + member)
        for actual, expected in (("ORACLE-CELLS.bin", "CELLS.bin"), ("ORACLE-RANKS.bin", "RAW-RANKS.bin")):
            require((dst/"oracle-replay"/actual).read_bytes() == (dst/expected).read_bytes(),
                    "CP138 independent table differs: " + expected)
    if n == "136":
        name = "docs/continuing-tender-post-charge.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP136 result document drift")
        raw = (dst/"CP135-LOCK.json").read_bytes()
        require(raw == (ROOT/"configs/continuing-tender-post-charge.json").read_bytes(), "CP136 registration drift")
        lock = json.loads(raw)
        copied = {"CP133-LOCK.json", "LOCK.json", "VALUE.json", "CP131-MATCHED.json",
                  "ledger127.py", "registration.json", "solve132.py", "solve134.py", "REPORT.json"}
        for label, item in lock["archives"].items():
            ref = HERE / "archives" / label
            require(sha(ref.read_bytes()) == item["sha256"], f"CP136 source archive drift: {label}")
            with ZipFile(ref) as upstream:
                for key, pin in item["members"].items():
                    source = upstream.read(key)
                    require(sha(source) == pin, f"CP136 source member drift: {label}/{key}")
                    if "-cp134-" in label and key in copied:
                        local = "CP134-REPORT.json" if key == "REPORT.json" else key
                        require((dst/local).read_bytes() == source, f"CP136 copied member drift: {key}")
    if n == "134":
        name = "docs/continuing-tender-terminal-response.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP134 result document drift")
        require((dst/"CP133-LOCK.json").read_bytes() ==
                (ROOT/"configs/continuing-tender-terminal-response.json").read_bytes(), "CP134 registration drift")
        lock = json.loads((dst/"CP133-LOCK.json").read_bytes())
        aliases = {"terminal130.py": "CP130-terminal130.py", "TERMINAL.json": "CP130-TERMINAL.json",
                   "MATCHED.json": "CP131-MATCHED.json"}
        for label, payload in lock["archives"].items():
            ref = HERE / "archives" / label
            require(sha(ref.read_bytes()) == payload["sha256"], f"CP134 source archive drift: {label}")
            with ZipFile(ref) as upstream:
                for key in payload["members"]:
                    require((dst/aliases.get(key,key)).read_bytes() == upstream.read(key),
                            f"CP134 source member drift: {key}")
    if n == "132":
        name = "docs/continuing-tender-continuation-value.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP132 result document drift")
        require((dst/"registration.json").read_bytes() ==
                (ROOT/"configs/continuing-tender-design.json").read_bytes(), "CP132 inherited registration drift")
        lock = json.loads((dst/"LOCK.json").read_bytes())
        cp127 = HERE / "archives" / "competition-purpose-cp127-continuing-tender-ledger.zip"
        cp131 = HERE / "archives" / "competition-purpose-cp131-matched-liquidity.zip"
        require(sha(cp127.read_bytes()) == lock["cp127_archive_sha256"], "CP132 CP127 archive drift")
        require(sha(cp131.read_bytes()) == lock["cp131_archive_sha256"], "CP132 CP131 archive drift")
        with ZipFile(cp127) as parent:
            require((dst/"ledger127.py").read_bytes() == parent.read("ledger127.py"),
                    "CP132 physical ledger not the parent ledger")
        with ZipFile(cp131) as parent:
            require((dst/"CP131-MATCHED.json").read_bytes() == parent.read("MATCHED.json"),
                    "CP132 H1 witness not the parent report")
    if n == "131":
        name = "docs/continuing-tender-matched-liquidity.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP131 result document drift")
        require((dst/"registration.json").read_bytes() ==
                (ROOT/"configs/continuing-tender-design.json").read_bytes(), "CP131 inherited registration drift")
        lock = json.loads((dst/"LOCK.json").read_bytes())
        cp127 = HERE / "archives" / "competition-purpose-cp127-continuing-tender-ledger.zip"
        cp130 = HERE / "archives" / "competition-purpose-cp130-terminal-support.zip"
        require(sha(cp127.read_bytes()) == lock["cp127_archive_sha256"], "CP131 CP127 archive drift")
        require(sha(cp130.read_bytes()) == lock["cp130_archive_sha256"], "CP131 CP130 archive drift")
        with ZipFile(cp127) as parent:
            require((dst/"ledger127.py").read_bytes() == parent.read("ledger127.py"),
                    "CP131 physical ledger not the parent ledger")
        with ZipFile(cp130) as parent:
            require((dst/"CP130-TERMINAL.json").read_bytes() == parent.read("TERMINAL.json"),
                    "CP131 H1 witness not the parent report")
    if n == "130":
        name = "docs/continuing-tender-terminal-support.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP130 result document drift")
        require((dst/"registration.json").read_bytes() ==
                (ROOT/"configs/continuing-tender-design.json").read_bytes(), "CP130 registration drift")
        lock = json.loads((dst/"LOCK.json").read_bytes())
        cp127 = HERE / "archives" / "competition-purpose-cp127-continuing-tender-ledger.zip"
        cp129 = HERE / "archives" / "competition-purpose-cp129-floor-screen.zip"
        require(sha(cp127.read_bytes()) == lock["cp127_archive_sha256"], "CP130 CP127 archive drift")
        require(sha(cp129.read_bytes()) == lock["cp129_archive_sha256"], "CP130 CP129 archive drift")
        with ZipFile(cp127) as parent:
            require((dst/"ledger127.py").read_bytes() == parent.read("ledger127.py"),
                    "CP130 frozen physical ledger not the parent ledger")
    if n == "129":
        name = "docs/continuing-tender-floor-screen.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP129 result document drift")
        require((dst/"registration.json").read_bytes() ==
                (ROOT/"configs/continuing-tender-design.json").read_bytes(), "CP129 registration drift")
        lock = json.loads((dst/"LOCK.json").read_bytes())
        cp127 = HERE / "archives" / "competition-purpose-cp127-continuing-tender-ledger.zip"
        cp128 = HERE / "archives" / "competition-purpose-cp128-cycle-margin.zip"
        require(sha(cp127.read_bytes()) == lock["cp127_archive_sha256"], "CP129 CP127 archive drift")
        require(sha(cp128.read_bytes()) == lock["cp128_archive_sha256"], "CP129 CP128 archive drift")
        with ZipFile(cp127) as parent:
            require((dst/"ledger127.py").read_bytes() == parent.read("ledger127.py"),
                    "CP129 frozen physical ledger not the parent ledger")
    if n == "128":
        name = "docs/continuing-tender-cycle-margin.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP128 result document drift")
        require((dst/"registration.json").read_bytes() ==
                (ROOT/"configs/continuing-tender-design.json").read_bytes(), "CP128 registration drift")
        cp127 = HERE / "archives" / "competition-purpose-cp127-continuing-tender-ledger.zip"
        lock = json.loads((dst/"LOCK.json").read_bytes())
        require(sha(cp127.read_bytes()) == lock["parent_archive_sha256"], "CP128 CP127 archive drift")
    if n == "127":
        name = "docs/continuing-tender-ledger.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP127 result document drift")
        require((dst/"registration.json").read_bytes() ==
                (ROOT/"configs/continuing-tender-design.json").read_bytes(), "CP127 registration drift")
    if n == "124":
        name = "docs/delivery-finance-joint-paid-purpose.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP124 result document drift")
        env = env | {"CP124_CHECKOUT": str(ROOT)}
    if n == "122":
        name = "docs/delivery-finance-mixed-filing.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP122 result document drift")
        run([PY, "hydrate122.py", str(ROOT)], dst, env)
    if n == "120":
        name = "docs/delivery-finance-tie-sensitivity.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP120 result document drift")
        run([PY, "hydrate120.py", str(ROOT)], dst, env)
    if n == "119":
        name = "docs/delivery-finance-public-signal-support.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP119 result document drift")
        run([PY, "hydrate119.py", str(ROOT)], dst, env)
    if n == "118":
        name = "docs/delivery-finance-public-signal-ledger.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP118 result document drift")
        run([PY, "hydrate118.py", str(ROOT)], dst, env)
    if n == "116":
        name = "docs/delivery-finance-disclosure-strategy.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP116 result document drift")
        run([PY, "hydrate116.py", str(ROOT)], dst, env)
    if n == "115":
        name = "docs/delivery-finance-disclosure-ledger.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP115 result document drift")
        run([PY, "hydrate115.py", str(ROOT)], dst, env)
    if n == "113":
        name = "docs/optional-delivery-advance-support.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP113 result document drift")
        run([PY, "hydrate113.py", str(ROOT)], dst, env)
    if n == "112":
        name = "docs/optional-delivery-advance-ledger.md"
        require((dst/name).read_bytes() == (ROOT/name).read_bytes(), "CP112 result document drift")
        run([PY, "hydrate112.py", str(ROOT)], dst, env)
    if n == "110":
        require((dst/"docs/priced-delivery-advance-support.md").read_bytes() ==
                (ROOT/"docs/priced-delivery-advance-support.md").read_bytes(), "CP110 result document drift")
        run([PY, "hydrate110.py", str(ROOT)], dst, env)
    if n == "109":
        require((dst/"docs/priced-delivery-advance-ledger.md").read_bytes() ==
                (ROOT/"docs/priced-delivery-advance-ledger.md").read_bytes(), "CP109 result document drift")
        run([PY, "hydrate109.py", str(ROOT)], dst, env)
    if n in {"106", "107"}:
        refs = {
            "cp099.json": ROOT/"docs/buyer-participation-protocol.json",
            "cp101.json": ROOT/"docs/buyer-strategy-execution.json",
            "CP103.json": ROOT/"docs/matched-liquidity-record-protocol.json",
            "cp100.zip": HERE/"archives/competition-purpose-cp100-buyer-participation.zip",
            "cp102.zip": HERE/"archives/competition-purpose-cp102-capability-strata.zip",
            "cp104.zip": HERE/"archives/competition-purpose-cp104-matched-liquidity-record.zip",
        }
        protocol = {
            "CP105.json": ROOT/"docs/delivery-bridge-protocol.json",
            "CP105.md": ROOT/"docs/delivery-bridge-protocol.md",
        }
        if n == "107":
            refs.update(protocol)
            refs["cp106.zip"] = HERE/"archives/competition-purpose-cp106-delivery-advance.zip"
        for local, reference in refs.items():
            target = dst/local
            require(not target.exists(), f"CP{n} cannot shadow published dependency: {local}")
            target.write_bytes(reference.read_bytes())
        if n == "106":
            for archive_member, tracked in protocol.items():
                require((dst/archive_member).read_bytes()==tracked.read_bytes(),
                        f"CP106 protocol drift: {archive_member}")
        else:
            require((dst/"docs/delivery-bridge-strategy.md").read_bytes() ==
                    (ROOT/"docs/delivery-bridge-strategy.md").read_bytes(), "CP107 result document drift")
            with ZipFile(dst/"cp106.zip") as previous:
                require(sha((dst/"cp106.zip").read_bytes()) ==
                        "e6abbaa6af09db64a7a30b0a7f2bca93816bc8fe34f3fb95040bc1985f426646",
                        "CP107 CP106 upstream archive drift")
                for name in ("bridge106.py", "replay106.py", "oracle106.py"):
                    target = dst/name
                    require(not target.exists(), f"CP107 cannot shadow published module: {name}")
                    target.write_bytes(previous.read(name))
    if n == "104":
        refs = {
            "cp095.zip": HERE/"archives/competition-purpose-cp095-slot-comparison.zip",
            "cp098.zip": HERE/"archives/competition-purpose-cp098-affine-price.zip",
            "cp100.zip": HERE/"archives/competition-purpose-cp100-buyer-participation.zip",
            "cp102.zip": HERE/"archives/competition-purpose-cp102-capability-strata.zip",
            "protocol.json": ROOT/"docs/buyer-participation-protocol.json",
            "freeze.json": ROOT/"docs/buyer-strategy-execution.json",
        }
        for local, reference in refs.items():
            target = dst/local
            require(not target.exists(), f"CP104 cannot shadow published dependency: {local}")
            target.write_bytes(reference.read_bytes())
        for archive_member, tracked in (
            ("CP103.json", "docs/matched-liquidity-record-protocol.json"),
            ("CP103.md", "docs/matched-liquidity-record-protocol.md"),
        ):
            require((dst/archive_member).read_bytes()==(ROOT/tracked).read_bytes(),
                    f"CP104 protocol drift: {archive_member}")
    if n == "102":
        for local, reference in (
            ("cp098.zip", "competition-purpose-cp098-affine-price.zip"),
            ("cp100.zip", "competition-purpose-cp100-buyer-participation.zip"),
        ):
            target = dst / local
            require(not target.exists(), f"CP102 cannot shadow published dependency: {local}")
            target.write_bytes((HERE / "archives" / reference).read_bytes())
        require((dst / "REPORT.json").stat().st_size <= 450_000, "CP102 report budget exceeded")

    test_run = run([PY, "-m", "unittest", "-v"], dst, env)
    require(b"Ran 0 tests" not in test_run and re.search(rb"Ran [1-9][0-9]* tests?", test_run),
            f"No tests discovered for CP{n}")
    for i, check in enumerate(PYTHON_CHECKS[n]):
        stdout = run([PY, *check], dst, env)
        if n == "119":
            receipt = ("REPLAY.json", "INDEPENDENT.json", "METRIC-AUDIT.json")[i]
            require(stdout == (dst / receipt).read_bytes(), f"CP119 {receipt} differs")
        if n == "124":
            receipt = ("REPLAY.txt", "WORKED.json")[i]
            require(stdout == (dst / receipt).read_bytes(), f"CP124 {receipt} differs")
            if i == 0:
                for name in ("JOINT.jsonl", "REPORT.json"):
                    require((dst/"replayed"/name).read_bytes() == (dst/name).read_bytes(),
                            f"CP124 {name} differs")
        if n == "122":
            receipt = ("REPLAY.txt", "INDEPENDENT.json")[i]
            require(stdout == (dst / receipt).read_bytes(), f"CP122 {receipt} differs")
        if n in {"107", "109", "110", "112", "113", "115", "116", "118", "120"}:
            receipt = ("REPLAY.json", "INDEPENDENT.json")[i]
            require(stdout == (dst / receipt).read_bytes(), f"CP{n} {receipt} differs")
        if n == "106":
            require(stdout == (dst / "REPORT.json").read_bytes(), "CP106 receipt differs")
        if n == "104":
            receipt = ("SOLVER-REPLAY.txt", "HAND-CHECKED.json",
                       "strategy104-oracle-receipt.json", "REPORT-REPLAY.txt")[i]
            require(stdout == (dst / receipt).read_bytes(), f"CP104 receipt differs: {receipt}")
        if n == "102":
            receipt = ("PHYSICAL-CHECK.json", "STRATEGY-CHECK.json", "READOUT.json")[i]
            require(stdout == (dst / receipt).read_bytes(), f"CP102 receipt differs: {receipt}")
        if n == "100":
            require(stdout == (dst / "TRACE.json").read_bytes(), "CP100 literal packet differs")
        if n == "098":
            receipt = ("CERTIFICATE.txt", "INDEPENDENT.txt", "PATH-REVIEW.txt")[i]
            require(stdout == (dst / receipt).read_bytes(), f"CP098 receipt differs: {receipt}")
            if i == 2:
                require((dst/"worked-replayed.json").read_bytes() == (dst/"WORKED.json").read_bytes(),
                        "CP098 worked trace replay differs")
        if n == "097":
            receipt = ("price-report.json", "INDEPENDENT.txt")[i]
            require(stdout == (dst / receipt).read_bytes(), f"CP097 receipt differs: {receipt}")
        if n == "095":
            receipt = ("CERTIFICATE.txt", "INDEPENDENT.txt", "PATH-REVIEW.txt")[i]
            require(stdout == (dst / receipt).read_bytes(), f"CP095 receipt differs: {receipt}")
            if i == 2:
                require((dst/"worked-replayed.json").read_bytes() == (dst/"WORKED.json").read_bytes(),
                        "CP095 worked trace replay differs")
        if n == "094":
            receipt = ("report.json", "INDEPENDENT.txt")[i]
            require(stdout == (dst / receipt).read_bytes(), f"CP094 receipt differs: {receipt}")
        if n == "092":
            receipt = ("SUMMARY.txt", "INDEPENDENT.txt", "PATH-REVIEW.txt")[i]
            require(stdout == (dst / receipt).read_bytes(), f"CP092 receipt differs: {receipt}")
        if n == "090":
            receipt = ("SUMMARY.txt", "INDEPENDENT.txt", "PATH-REVIEW.txt", "READOUT.json")[i]
            require(stdout == (dst / receipt).read_bytes(), f"CP090 receipt differs: {receipt}")
        if i == 0 and n == "088":
            require(stdout == (dst / "report.json").read_bytes(), "CP088 event replay differs")
        if i == 0 and n in {"010", "011", "013", "014", "064", "065", "066", "067", "068", "069", "070", "071", "072", "073", "074", "075", "076", "077", "078", "079", "080", "081", "082", "083", "084", "085", "086"}:
            require(stdout == (dst / "summary.json").read_bytes(), f"Summary replay differs: CP{n}")
        if i == 1 and n in {"014", "016", "017", "018", "019", "020", "021", "022", "023", "024", "025", "026", "027", "028", "029", "030", "031", "032", "033", "034", "035", "036", "037", "038", "039", "040", "041", "042", "043", "044", "045", "046", "047", "048", "049", "050", "051", "052", "053", "054", "055", "056", "057", "058", "059", "060", "061", "062", "063", "064", "065", "066", "067", "068", "069", "070", "071", "072", "073", "074", "075", "076", "077", "078", "079", "080", "081", "082", "083", "084", "085", "086", "088"}:
            require(stdout == (dst / "INDEPENDENT.txt").read_bytes(), f"CP{n} oracle receipt differs")
    if n == "102":
        with tempfile.TemporaryDirectory() as isolated:
            out = Path(isolated)
            (out / "BASIS.bin").write_bytes((dst / "BASIS.bin").read_bytes())
            text = run([PY, "solve102.py", "--out", str(out)], dst, env)
            require(text == (dst / "STRATEGY-REPLAY.json").read_bytes(), "CP102 solver receipt differs")
            for filename in ("REPORT.json", "CEILINGS.bin", "SUPPORT.bin", "QUALIFY.bin"):
                require((out / filename).read_bytes() == (dst / filename).read_bytes(),
                        f"CP102 solver output differs: {filename}")
    if n in {"013", "014"}:
        require((dst/"replayed-grid.csv").read_bytes() == (dst/"grid.csv").read_bytes(),
                f"Grid replay differs: CP{n}")
    if n == "015":
        require((dst/"replayed-frontier.json").read_bytes() == (dst/"frontier.json").read_bytes(),
                "CP015 frontier replay differs")
    if n == "016":
        require((dst/"replayed-settlement.json").read_bytes() == (dst/"settlement.json").read_bytes(),
                "CP016 settlement replay differs")
    if n == "017":
        require((dst/"replayed-collection.json").read_bytes() == (dst/"collection.json").read_bytes(),
                "CP017 collection replay differs")
    if n == "018":
        require((dst/"replayed-remedy.json").read_bytes() == (dst/"remedy.json").read_bytes(),
                "CP018 receipt replay differs")
    if n == "019":
        require((dst/"replayed-selective.json").read_bytes() == (dst/"selective.json").read_bytes(),
                "CP019 selective repair replay differs")
    if n == "020":
        require((dst/"replayed-attempts.json").read_bytes() == (dst/"attempts.json").read_bytes(),
                "CP020 attempt lineage replay differs")
    if n == "021":
        require((dst/"replayed-receipt-audit.json").read_bytes() == (dst/"receipt_audit.json").read_bytes(),
                "CP021 recipient audit replay differs")
    if n == "022":
        require((dst/"replayed-audit-design.json").read_bytes() == (dst/"audit_design.json").read_bytes(),
                "CP022 audit replay differs")
    if n == "023":
        require((dst/"replayed-resolution.json").read_bytes() == (dst/"resolution.json").read_bytes(),
                "CP023 audit resolution replay differs")
    if n == "024":
        require((dst/"replayed-two-stage.json").read_bytes() == (dst/"two_stage.json").read_bytes(),
                "CP024 selective resolution replay differs")
    if n == "025":
        require((dst/"replayed-overlap.json").read_bytes() == (dst/"overlap.json").read_bytes(),
                "CP025 evidence overlap replay differs")
    if n == "026":
        require((dst/"replayed-contract.json").read_bytes() == (dst/"contract.json").read_bytes(),
                "CP026 verified transfer replay differs")
    if n == "027":
        require((dst/"replayed-investments.json").read_bytes() == (dst/"investments.json").read_bytes(),
                "CP027 service/documentation replay differs")
    if n == "028":
        require((dst/"replayed-validation.json").read_bytes() == (dst/"validation.json").read_bytes(),
                "CP028 blind validation replay differs")
    if n == "029":
        require((dst/"replayed-allocation.json").read_bytes() == (dst/"allocation.json").read_bytes(),
                "CP029 fallible certificates replay differs")
    if n == "030":
        require((dst/"replayed-pilot.json").read_bytes() == (dst/"pilot.json").read_bytes(),
                "CP030 pilot allocation replay differs")
    if n == "031":
        require((dst/"replayed-predictor.json").read_bytes() == (dst/"predictor.json").read_bytes(),
                "CP031 pilot predictor replay differs")
    if n == "032":
        require((dst/"replayed-contrast.json").read_bytes() == (dst/"contrast.json").read_bytes(),
                "CP032 fixed score replay differs")
    if n == "033":
        require((dst/"replayed-threshold.json").read_bytes() == (dst/"threshold.json").read_bytes(),
                "CP033 matched threshold replay differs")
    if n == "034":
        require((dst/"replayed-entry.json").read_bytes() == (dst/"entry.json").read_bytes(),
                "CP034 funded entry replay differs")
    if n == "035":
        require((dst/"replayed-beliefs.json").read_bytes() == (dst/"beliefs.json").read_bytes(),
                "CP035 bounded beliefs replay differs")
    if n == "036":
        require((dst/"replayed-preview.json").read_bytes() == (dst/"preview.json").read_bytes(),
                "CP036 pre-entry preview replay differs")
    if n == "037":
        require((dst/"replayed-budget.json").read_bytes() == (dst/"budget.json").read_bytes(),
                "CP037 budget tiers replay differs")
    if n == "038":
        require((dst/"replayed-reserve.json").read_bytes() == (dst/"reserve.json").read_bytes(),
                "CP038 cash reserve replay differs")
    if n == "039":
        require((dst/"replayed-quota.json").read_bytes() == (dst/"quota.json").read_bytes(),
                "CP039 reserve quota replay differs")
    if n == "040":
        require((dst/"replayed-notice.json").read_bytes() == (dst/"notice.json").read_bytes(),
                "CP040 availability notice replay differs")
    if n == "041":
        require((dst/"replayed-map.json").read_bytes() == (dst/"map.json").read_bytes(),
                "CP041 decision map replay differs")
    if n == "042":
        require((dst/"replayed-blind.json").read_bytes() == (dst/"blind.json").read_bytes(),
                "CP042 blind frontier replay differs")
    if n == "043":
        require((dst/"replayed-award.json").read_bytes() == (dst/"award.json").read_bytes(),
                "CP043 award timing replay differs")
    if n == "044":
        require((dst/"replayed-stage.json").read_bytes() == (dst/"stage.json").read_bytes(),
                "CP044 staged verification replay differs")
    if n == "045":
        require((dst/"replayed-notice.json").read_bytes() == (dst/"notice.json").read_bytes(),
                "CP045 execution notice replay differs")
    if n == "046":
        require((dst/"replayed-noisy.json").read_bytes() == (dst/"noisy.json").read_bytes(),
                "CP046 noisy notice replay differs")
    if n == "047":
        require((dst/"replayed-price.json").read_bytes() == (dst/"price.json").read_bytes(),
                "CP047 optional notice price replay differs")
    if n == "048":
        require((dst/"replayed-provider.json").read_bytes() == (dst/"provider.json").read_bytes(),
                "CP048 provider band replay differs")
    if n == "049":
        require((dst/"replayed-setup.json").read_bytes() == (dst/"setup.json").read_bytes(),
                "CP049 shared setup replay differs")
    if n == "050":
        require((dst/"replayed-review.json").read_bytes() == (dst/"review.json").read_bytes(),
                "CP050 local review clock replay differs")
    if n == "051":
        require((dst/"replayed-denial.json").read_bytes() == (dst/"denial.json").read_bytes(),
                "CP051 joint approval and demand replay differs")
    if n == "052":
        require((dst/"replayed-selective-review.json").read_bytes() == (dst/"selective.json").read_bytes(),
                "CP052 selective review replay differs")
    if n == "053":
        require((dst/"replayed-regret.json").read_bytes() == (dst/"regret.json").read_bytes(),
                "CP053 audit regret replay differs")
    if n == "063":
        require((dst/"replayed-optional.json").read_bytes() == (dst/"optional.json").read_bytes(),
                "CP063 optional validation replay differs")
    if n == "062":
        require((dst/"replayed-adaptive.json").read_bytes() == (dst/"adaptive.json").read_bytes(),
                "CP062 adaptive validation replay differs")
    if n == "061":
        require((dst/"replayed-budget.json").read_bytes() == (dst/"budget.json").read_bytes(),
                "CP061 validation budget replay differs")
    if n == "060":
        require((dst/"replayed-validation.json").read_bytes() == (dst/"validation.json").read_bytes(),
                "CP060 validation sample replay differs")
    if n == "059":
        require((dst/"replayed-ambiguity.json").read_bytes() == (dst/"ambiguity.json").read_bytes(),
                "CP059 pooled ambiguity replay differs")
    if n == "058":
        require((dst/"replayed-directional.json").read_bytes() == (dst/"directional.json").read_bytes(),
                "CP058 directional error replay differs")
    if n == "057":
        require((dst/"replayed-certificate.json").read_bytes() == (dst/"certificate.json").read_bytes(),
                "CP057 clock certificate replay differs")
    if n == "056":
        require((dst/"replayed-selection.json").read_bytes() == (dst/"selection.json").read_bytes(),
                "CP056 selected timing replay differs")
    if n == "055":
        require((dst/"replayed-joint.json").read_bytes() == (dst/"joint.json").read_bytes(),
                "CP055 joint timing replay differs")
    if n == "054":
        require((dst/"replayed-clocks.json").read_bytes() == (dst/"clocks.json").read_bytes(),
                "CP054 two clocks replay differs")
    if n == "127":
        require((dst/"ledger-replayed.json").read_bytes() == (dst/"LEDGER.json").read_bytes(),
                "CP127 ledger replay differs")
        require(run([PY, "oracle127.py"], dst, env) == (dst/"ORACLE.txt").read_bytes(),
                "CP127 independent receipt differs")
    if n == "136":
        require((dst/"post-charge-replayed.json").read_bytes() == (dst/"REPORT.json").read_bytes(),
                "CP136 held-L replay differs")
        require(run([PY, "oracle136.py"], dst, env) == (dst/"ORACLE.txt").read_bytes(),
                "CP136 independent receipt differs")
    if n == "134":
        require((dst/"response-replayed.json").read_bytes() == (dst/"REPORT.json").read_bytes(),
                "CP134 terminal-response replay differs")
        require(run([PY, "oracle134.py"], dst, env) == (dst/"ORACLE.txt").read_bytes(),
                "CP134 independent receipt differs")
    if n == "132":
        require((dst/"value-replayed.json").read_bytes() == (dst/"VALUE.json").read_bytes(),
                "CP132 bounded own best-response replay differs")
        require(run([PY, "oracle132.py"], dst, env) == (dst/"ORACLE.txt").read_bytes(),
                "CP132 independent receipt differs")
    if n == "131":
        require((dst/"matched-replayed.json").read_bytes() == (dst/"MATCHED.json").read_bytes(),
                "CP131 held continuation replay differs")
        require(run([PY, "oracle131.py"], dst, env) == (dst/"ORACLE.txt").read_bytes(),
                "CP131 independent receipt differs")
    if n == "130":
        require((dst/"terminal-replayed.json").read_bytes() == (dst/"TERMINAL.json").read_bytes(),
                "CP130 finite terminal replay differs")
        require(run([PY, "oracle130.py"], dst, env) == (dst/"ORACLE.txt").read_bytes(),
                "CP130 independent receipt differs")
    if n == "129":
        require((dst/"screen-replayed.json").read_bytes() == (dst/"SCREEN.json").read_bytes(),
                "CP129 finite screen replay differs")
        require(run([PY, "oracle129.py"], dst, env) == (dst/"ORACLE.txt").read_bytes(),
                "CP129 independent receipt differs")
    if n == "128":
        require((dst/"margin-replayed.json").read_bytes() == (dst/"MARGIN.json").read_bytes(),
                "CP128 margin replay differs")
        require(run([PY, "oracle128.py"], dst, env) == (dst/"ORACLE.txt").read_bytes(),
                "CP128 independent receipt differs")
    print(f"CP{n}: {re.search(rb'Ran [0-9]+ tests?', test_run)[0].decode()}, independent replay passed",
          flush=True)


def lean_checks(item, dst, env):
    source, audit = item["lean_source"], item["lean_audit"]
    source_text = (dst / f"{source}.lean").read_text()
    expected = re.findall(r"^theorem\s+(\w+)", source_text, flags=re.MULTILINE)
    require(len(expected) == len(set(expected)) == item["theorems"], f"Theorem coverage: {source}")
    require(not re.search(r"^\s*(?:axiom|unsafe)\b|\b(?:sorry|admit|native_decide)\b", source_text),
            f"Unpermitted declaration or proof shortcut: {source}")
    with tempfile.TemporaryDirectory() as output:
        run(["lean", "-DwarningAsError=true", "-o", str(Path(output) / f"{source}.olean"),
             f"{source}.lean"], dst, env)
        text = run(["lean", "-DwarningAsError=true", f"{audit}.lean"], dst,
                   env | {"LEAN_PATH": output})
        if item["run"] == "322":
            run(["lean", "-DwarningAsError=true", "test_relax.lean"], dst,
                env | {"LEAN_PATH": output})
        if item["run"] == "321":
            run(["lean", "-DwarningAsError=true", "test_line.lean"], dst,
                env | {"LEAN_PATH": output})
        if item["run"] == "320":
            run(["lean", "-DwarningAsError=true", "test_dual.lean"], dst,
                env | {"LEAN_PATH": output})
        if item["run"] == "319":
            run(["lean", "-DwarningAsError=true", "test_spend.lean"], dst,
                env | {"LEAN_PATH": output})
        if item["run"] == "318":
            run(["lean", "-DwarningAsError=true", "test_blend.lean"], dst,
                env | {"LEAN_PATH": output})
        if item["run"] == "317":
            run(["lean", "-DwarningAsError=true", "test_signed.lean"], dst,
                env | {"LEAN_PATH": output})
        if item["run"] == "316":
            run(["lean", "-DwarningAsError=true", "test_gap.lean"], dst,
                env | {"LEAN_PATH": output})
        if item["run"] == "315":
            run(["lean", "-DwarningAsError=true", "test_prices.lean"], dst,
                env | {"LEAN_PATH": output})
        if item["run"] == "314":
            run(["lean", "-DwarningAsError=true", "test_chance.lean"], dst,
                env | {"LEAN_PATH": output})
        if item["run"] == "313":
            run(["lean", "-DwarningAsError=true", "test_mix.lean"], dst,
                env | {"LEAN_PATH": output})
        if item["run"] == "312":
            run(["lean", "-DwarningAsError=true", "test_local.lean"], dst,
                env | {"LEAN_PATH": output})
        if item["run"] == "311":
            run(["lean", "-DwarningAsError=true", "test_allow.lean"], dst,
                env | {"LEAN_PATH": output})
        if item["run"] == "310":
            run(["lean", "-DwarningAsError=true", "test_protect.lean"], dst,
                env | {"LEAN_PATH": output})
        if item["run"] == "309":
            run(["lean", "-DwarningAsError=true", "test_price.lean"], dst,
                env | {"LEAN_PATH": output})
        if item["run"] == "308":
            run(["lean", "-DwarningAsError=true", "test_pair.lean"], dst,
                env | {"LEAN_PATH": output})
        if item["run"] == "307":
            run(["lean", "-DwarningAsError=true", "test_kit.lean"], dst,
                env | {"LEAN_PATH": output})
        if item["run"] == "306":
            run(["lean", "-DwarningAsError=true", "test_budget.lean"], dst,
                env | {"LEAN_PATH": output})
        if item["run"] == "305":
            run(["lean", "-DwarningAsError=true", "test_transfer.lean"], dst,
                env | {"LEAN_PATH": output})
        if item["run"] == "304":
            run(["lean", "-DwarningAsError=true", "test_library.lean"], dst,
                env | {"LEAN_PATH": output})
        if item["run"] == "303":
            run(["lean", "-DwarningAsError=true", "test_cover.lean"], dst,
                env | {"LEAN_PATH": output})
        if item["run"] == "302":
            run(["lean", "-DwarningAsError=true", "test_placement.lean"], dst,
                env | {"LEAN_PATH": output})
        if item["run"] == "301":
            run(["lean", "-DwarningAsError=true", "test_rotation.lean"], dst,
                env | {"LEAN_PATH": output})
        if item["run"] == "300":
            run(["lean", "-DwarningAsError=true", "test_capmargin.lean"], dst,
                env | {"LEAN_PATH": output})
        if item["run"] == "299":
            run(["lean", "-DwarningAsError=true", "test_sharedprefix.lean"], dst,
                env | {"LEAN_PATH": output})
        if item["run"] == "298":
            run(["lean", "-DwarningAsError=true", "test_poolfeedback.lean"], dst,
                env | {"LEAN_PATH": output})
    if (dst / "LEAN-AUDIT.txt").exists():
        require(text == (dst / "LEAN-AUDIT.txt").read_bytes(), f"Lean replay drift: {source}")
    theorem_names = []
    for line in text.decode().splitlines():
        m = re.fullmatch(r"'([\w.]+)' (?:does not depend on any axioms|depends on axioms: \[(.*)\])", line)
        require(m is not None, f"Unrecognized axiom audit: {line}")
        theorem_names.append(m[1].split(".")[-1])
        require(not m[2] or set(m[2].split(", ")) <= ALLOWED, f"Unexpected axioms: {line}")
    require(sorted(theorem_names) == sorted(expected), f"Lean audit coverage mismatch: {source}")
    print(f"CP{item['run']}: {len(expected)} standalone Lean declarations audited", flush=True)


def archive_shards(registry):
    """Return disjoint CI lanes and the backward-compatible aggregate commands."""
    ids = [row["run"] for row in registry]
    bounds = ("062", "140", "160", "165", "270", "282", "286", "289", "292", "294", "297", "298", "300", "301", "304", "306", "309")
    require(all(ids.count(n) == 1 for n in bounds), "Missing or duplicate archive shard boundary")
    i, j, k, l, m, n, o, q, r, s, v, t, y, z, w, a, b = (ids.index(n) + 1 for n in bounds)
    require(1 < i < j < k < l < m < n < o < q < r < s < v < t < y < z < w < a < b < len(ids), "Empty or invalid archive shard")
    return {"early": registry[:i], "late-head": registry[i:j], "late-tail": registry[j:k],
            "recent-head": registry[k:l], "latest-head": registry[l:m],
            "latest-tail-head": registry[m:n], "latest-new-head": registry[n:o],
            "latest-inc-head": registry[o:q], "latest-current-head": registry[q:r],
            "latest-screen-head": registry[r:s], "latest-observe-early": registry[s:v],
            "latest-observe-tail": registry[v:t], "latest-observe-head": registry[s:t],
            "latest-prefix-early": registry[t:y], "latest-prefix-tail": registry[y:z],
            "latest-prefix-head": registry[t:z], "latest-placement-head": registry[z:w],
            "latest-transfer-head": registry[w:a], "latest-extension-head": registry[a:b],
            "latest-protected": registry[b:], "latest-extension": registry[a:],
            "latest-transfer": registry[w:], "latest-placement": registry[z:],
            "latest-prefix": registry[t:], "latest-observe": registry[s:],
            "latest-screen": registry[r:], "latest-current": registry[q:],
            "latest-new-inc": registry[o:], "latest-tail-new": registry[n:],
            "latest-tail": registry[m:],
            "late": registry[i:k], "latest": registry[l:], "recent": registry[k:]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("manifest", "python", "lean"))
    parser.add_argument("--archive-shard", choices=("early", "late-head", "late-tail", "recent-head", "latest-head", "latest-tail-head", "latest-new-head", "latest-inc-head", "latest-current-head", "latest-screen-head", "latest-observe-early", "latest-observe-tail", "latest-observe-head", "latest-prefix-early", "latest-prefix-tail", "latest-prefix-head", "latest-placement-head", "latest-transfer-head", "latest-extension-head", "latest-protected", "latest-extension", "latest-transfer", "latest-placement", "latest-prefix", "latest-observe", "latest-screen", "latest-current", "latest-new-inc", "latest-tail-new", "latest-tail", "late", "latest", "recent"),
                        help="run one Python lane; late, latest, latest-tail, latest-tail-new, latest-new-inc, latest-current, latest-screen, latest-observe-head, latest-observe, latest-prefix-head, latest-prefix, latest-placement, latest-transfer, latest-extension and recent remain backward-compatible aggregates")
    args = parser.parse_args()
    mode = args.mode
    if args.archive_shard and mode != "python":
        parser.error("--archive-shard requires python mode")
    registry = json.loads((HERE / "archives.json").read_bytes())
    require([x["run"] for x in registry] == [f"{i:03d}" for i in range(9, 87)] + ["088", "090", "092", "094", "095", "097", "098", "100", "102", "104", "106", "107", "109", "110", "112", "113", "115", "116", "118", "119", "120", "122", "124", "127", "128", "129", "130", "131", "132", "134", "136", "138", "140", "141", "142", "143", "144", "145", "146", "147", "148", "149", "150", "151", "152", "153", "154", "155", "156", "157", "158", "159", "160", "161", "162", "163", "164", "165", "166", "167", "168", "169", "170", "171", "172", "173", "174", "175", "176", "177", "178", "179", "180", "181", "182", "183", "184", "185", "186", "187", "188", "189", "190", "191", "192", "193", "194", "195", "196", "197", "198", "199", "200", "201", "202", "203", "204", "205", "206", "207", "208", "209", "210", "211", "212", "213", "214", "215", "216", "217", "218", "219", "220", "221", "222", "223", "224", "225", "226", "227", "228", "229", "230", "231", "232", "233", "234", "235", "236", "237", "238", "239", "240", "241", "242", "243", "244", "245", "246", "247", "248", "249", "250", "251", "252", "253", "254", "255", "256", "257", "258", "259", "260", "261", "262", "263", "264", "265", "266", "267", "268", "269", "270", "271", "272", "273", "274", "275", "276", "277", "278", "279", "280", "281", "282", "283", "284", "285", "286", "287", "288", "289", "290", "291", "292", "293", "294", "295", "296", "297", "298", "299", "300", "301", "302", "303", "304", "305", "306", "307", "308", "309", "310", "311", "312", "313", "314", "315", "316", "317", "318", "319", "320", "321", "322"],
            "Unexpected ordered study archive roster; design-only runs are omitted")
    require({x["archive"] for x in registry} == {x.name for x in (HERE/"archives").glob("*.zip")},
            "Archive registry differs from tracked ZIPs")
    selected = archive_shards(registry)[args.archive_shard] if args.archive_shard else registry
    if mode == "python" and args.archive_shard in (None, "early"):
        print(run([PY, "verify.py"], HERE / "dfe-spot-check", os.environ).decode().strip(), flush=True)
    if args.archive_shard:
        print(f"Python archive shard {args.archive_shard}: "
              f"{len(selected)} entries, CP{selected[0]['run']} through CP{selected[-1]['run']}.",
              flush=True)
    # Extracted studies run outside formal/, so Elan cannot discover its
    # lean-toolchain by walking parent directories. Pin that same version
    # explicitly for every subprocess without modifying any user default.
    if mode == "lean":
        lean_env = os.environ | {"ELAN_TOOLCHAIN": LEAN_TOOLCHAIN.read_text().strip()}
        require(b"version 4.19.0," in run(["lean", "--version"], ROOT, lean_env), "Lean 4.19.0 required")
    selected_count = len(selected)
    with tempfile.TemporaryDirectory() as work:
        if mode == "python" and args.archive_shard == "latest-extension-head":
            extension_chain(Path(work), selected)
            selected = []
        elif mode == "python" and args.archive_shard == "latest-protected":
            cut = len(PROTECTED_CHAIN)
            extension_chain(Path(work), selected[:cut], PROTECTED_CHAIN, protected_member_tests)
            selected = selected[cut:]
        for item in selected:
            n = item["run"]
            dst = Path(work) / n
            dst.mkdir()
            unpack(item, dst)
            if n == "009":
                run(["git", "apply", "--reverse", "--check",
                     str(dst / "CP009-matched-verification.patch")], ROOT)
            elif mode == "python":
                python_checks(n, dst)
            elif mode == "lean":
                lean_checks(item, dst, lean_env)
    print(f"All {selected_count} exact archive pins and registered {mode} checks passed.")


if __name__ == "__main__":
    main()
