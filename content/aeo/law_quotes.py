#!/usr/bin/env python3
"""GEO pass (9 Dec 2026): "What the law says" block after the Short answer on 18 guides (+10 new guides, 11 Dec 2026).

Why: the GEO study (Aggarwal et al., KDD 2024, arXiv 2311.09735) found quotations from
credible sources, cited sources and statistics raise a page's visibility in generative
engine answers by 30-40%; keyword stuffing lowers it. Google (May 2025) asks for unique,
accurate content and structured data that matches the page. Each block quotes the Income
Tax Ordinance 2001 verbatim (FBR PDF, amended up to 30 June 2026), one section per page,
so no two pages share the text (overlap gate). Idempotent (marker class ka-law).
"""
import html, os, re

ROOT = os.path.join(os.path.dirname(__file__), '..', '..')
PDF = 'https://download1.fbr.gov.pk/Docs/2026724177725705IncomeTaxOrdinanace2001.pdf'
CHECKED = '9 December 2026'

RULES = ('Income Tax Rules 2002, rule', 'as amended up to 15 September 2026',
         'https://download1.fbr.gov.pk/Docs/20269211394336470IncomeTaxRules2002.pdf', 'FBR, Income Tax Rules PDF')

Q = {
 'wealth-statement.html': ('116(3)', 'Where a person, who has furnished a wealth statement, discovers any omission or wrong statement therein, he may, without prejudice to any liability incurred by him under any provision of this Ordinance, furnish a revised wealth statement along with the revised wealth reconciliation and the reasons for filing revised wealth statement, under intimation to the Commissioner in the prescribed form and manner, at any time before the receipt of notice under sub-section (9) of section 122, for the tax year to which it relates.'),
 'blogs/atl-surcharge-2026-pakistan.html': ('182A(1)(a)', 'where a person fails to file a return of income under section 114 by the due date as specified in section 118 or by the date as extended by the Board under section 214A or extended by the Commissioner under section 119, as the case may be, such person shall— (a) not be included in the active taxpayers\' list for the year for which return was not filed within the due date'),
 'blogs/cash-withdrawal-tax-non-filer-pakistan-2026.html': ('231AB(1)', 'Every banking company shall deduct advance adjustable tax at the rate of 0.8% of the cash withdrawal from a person whose name is not appearing in the active taxpayers’ list on the sum total of the payments for cash withdrawal in a day, exceeding fifty thousand rupees.'),
 'property-tax-guide-pakistan.html': ('236K(1)', 'Any person responsible for registering, recording or attesting transfer of any immovable property shall at the time of registering, recording or attesting the transfer shall collect from the purchaser or transferee advance tax at the rate specified in Division XVIII of Part IV of the First Schedule.'),
 'blogs/property-transfer-tax-2026-27-pakistan-236c-236k.html': ('236C(1)', 'any person responsible for registering, recording or attesting transfer of any immovable property shall at the time of registering, recording or attesting the transfer shall collect from the seller or transferor advance tax at the rate specified in Division X of Part IV of the First Schedule'),
 'blogs/tax-on-foreign-remittance-pakistan.html': ('111(4)', 'Sub-section (1) does not apply to any amount of foreign exchange remitted from outside Pakistan through normal banking channels not exceeding five million Rupees in a tax year that is en-cashed into rupees by a scheduled bank and a certificate from such bank is produced to that effect.'),
 'freelancer-tax-pakistan.html': ('154A(1)(a)', 'Every authorized dealer in foreign exchange shall, at the time of realization of foreign exchange proceeds on account of the following, deduct tax from the proceeds at the rates specified in Division IVA of Part III of the First Schedule – (a) exports of computer software or IT services or IT enabled services where the exporter is registered with and duly certified by the Pakistan Software Export Board (PSEB).'),
 'withholding-tax.html': ('153(3)', 'The tax deductible under sub-section (1) and under sub-section (2) of this section, on the income of a resident person, shall be minimum tax.'),
 'blogs/minimum-tax-section-113-pakistan.html': ('113(1)', 'This section shall apply to a resident company, permanent establishment of a non-resident company, an individual (having turnover of hundred million rupees or above in the tax year 2017 or in any subsequent tax year) and an association of persons (having turnover of hundred million rupees or above in the tax year 2017 or in any subsequent tax year)'),
 'blogs/tax-on-prize-bonds-pakistan-2026.html': ('156(3)', 'The tax deductible under sub-section (1) or collected under sub-section (2) shall be final tax on the income from prizes or winnings referred to in the said sub-sections.'),
 'blogs/rental-income-tax-pakistan-2026.html': ('155(1)', 'Every prescribed person making a payment in full or part (including a payment by way of advance) to any person on account of rent of immovable property (including rent of furniture and fixtures, and amounts for services relating to such property) shall deduct tax from the gross amount of rent paid at the rate specified in Division V of Part III of the First Schedule.'),
 'blogs/tax-on-rental-income-pakistan-2026.html': ('15A(1)(a)', 'In respect of repairs to a building, an allowance equal to one-fifth of the rent chargeable to tax in respect of the building for the year, computed before any deduction allowed under this section'),
 'blogs/tax-for-commission-agents-pakistan.html': ('233(3)', 'Where any tax is required to be collected from a person under sub-section (1), such tax shall be the minimum tax on the income of such persons.'),
 'tax-filing-exporters-pakistan.html': ('154(4)', 'The tax deductible under this section shall be a minimum tax on the income arising from the transactions referred to in this section.'),
 'blogs/how-to-become-active-filer-pakistan-2026.html': ('114(1)(ab)', 'every person (other than a company) whose taxable income for the year exceeds the maximum amount that is not chargeable to tax under this Ordinance for the year'),
 'blogs/partnership-firm-tax-pakistan.html': ('92(1)', 'An association of persons shall be liable to tax separately from the members of the association and where the association of persons has paid tax the amount received by a member of the association in the capacity as member out of the income of the association shall be exempt from tax'),
 'blogs/tax-on-inheritance-pakistan.html': ('79(1)(b)', 'no gain or loss shall be taken to arise on the disposal of an asset – ... (b) by reason of the transmission of the asset to an executor or beneficiary on the death of a person'),
 'blogs/double-taxation-treaty-pakistan.html': ('103(1)', 'Where a resident taxpayer derives foreign source income chargeable to tax under this Ordinance in respect of which the taxpayer has paid foreign income tax, the taxpayer shall be allowed a tax credit of an amount equal to the lesser of – (a) the foreign income tax paid; or (b) the Pakistan tax payable in respect of the income.'),
 'blogs/fbr-notice-114-4-non-filer-return-reply-pakistan.html': ('114(4)', 'Subject to sub-section (5), the Commissioner may, by notice in writing, require any person who, in the Commissioner’s opinion, is required to file a return of income under this section for a tax year or assessment year but who has failed to do so to furnish a return of income for that year within thirty days from the date of service of such notice or such longer or shorter period as may be specified in such notice or as the Commissioner may allow.', '11 December 2026'),
 'blogs/fbr-notice-120-3-incomplete-return-pakistan.html': ('120(3)', 'Where the return of income furnished is not complete, the Commissioner shall issue a notice to the taxpayer informing him of the deficiencies (other than incorrect amount of tax payable on taxable income, as specified in the return, or short payment of tax payable) and directing him to provide such information, particulars, statement or documents by such date specified in the notice.', '11 December 2026'),
 'blogs/fbr-demand-notice-section-137-2-pakistan.html': ('137(2)', 'Where any tax is payable under an assessment order or an amended assessment order or any other order issued by the Commissioner under this Ordinance, a notice shall be served upon the taxpayer in the prescribed form specifying the amount payable and thereupon the sum so specified shall be paid within thirty days from the date of service of the notice', '11 December 2026'),
 'blogs/fbr-recovery-notice-section-138-pakistan.html': ('138(2)', 'If the amount referred to in the notice issued under sub-section (1) is not paid within the time specified therein or within the further time, if any, allowed by the Commissioner, the Commissioner may proceed to recover from the taxpayer the said amount by one or more of the following modes', '11 December 2026'),
 'blogs/fbr-bank-account-attachment-section-140-pakistan.html': ('140(1)', 'For the purpose of recovering any tax due by a taxpayer, the Commissioner may, by notice, in writing, require any person – (a) owing or who may owe money to the taxpayer; or (b) holding or who may hold money for, or on account of the taxpayer; ... to pay to the Commissioner so much of the money as set out in the notice by the date set out in the notice', '11 December 2026'),
 'blogs/fbr-notice-161-1a-withholding-default-pakistan.html': ('161(1A)', 'No recovery under sub-section (1) shall be made unless the person referred to in sub-section (1) has been provided with an opportunity of being heard.', '11 December 2026'),
 'blogs/fbr-penalty-notice-section-182-2-reply-pakistan.html': ('182(2), proviso', 'Provided that where the taxpayer admits his default he may voluntarily pay the amount of penalty due under this section.', '11 December 2026'),
 'blogs/wealth-statement-overseas-pakistanis-non-resident.html': ('116(2)', 'Every resident taxpayer being an individual filing a return of income for any tax year shall furnish a wealth statement and wealth reconciliation statement for that year along with such return', '11 December 2026'),
 'blogs/fbr-property-valuation-table-2026-pakistan.html': ('68(4)', 'Notwithstanding anything contained in sub-sections (1) and (3), the Board may, from time to time, by notification in the official Gazette, determine the fair market value of immovable property of the area or areas as may be specified in the notification.', '11 December 2026'),
 'blogs/convert-sole-proprietorship-to-private-limited-company-pakistan.html': ('77(1)', 'The consideration received by a person on disposal of an asset shall be the total amount received by the person for the asset or the fair market value thereof, whichever is the higher, including the fair market value of any consideration received in kind determined at the time of disposal.', '11 December 2026'),
 'blogs/sole-proprietorship-registration-karachi.html': ('181(1A)', 'Every online marketplace or courier service, involved in e-commerce by supplying or delivering digitally ordered goods or services from within Pakistan, shall not allow any vendor to use its platform services to carry out e-commerce transactions unless such vendors have been registered under this Ordinance.', '13 December 2026'),
 'blogs/sole-proprietorship-registration-hyderabad.html': ('174(3)', 'The accounts and documents required to be maintained under this section shall be maintained for six years after the end of the tax year to which they relate', '13 December 2026'),
 'blogs/sole-proprietorship-registration-islamabad.html': ('68(5)', 'Where the fair market value of any immovable property of an area or areas has not been determined by the Board in the notification referred to in sub-section (4), the fair market value of such immovable property shall be deemed to be the value fixed by the District Officer (Revenue) or provincial or any other authority authorized in this behalf for the purposes of stamp duty.', '13 December 2026'),
 'blogs/sole-proprietorship-registration-rawalpindi.html': ('174(1)', 'Unless otherwise authorised by the Commissioner, every taxpayer shall maintain in Pakistan such accounts, documents and records as may be prescribed.', '13 December 2026'),
 'blogs/sole-proprietorship-registration-peshawar.html': ('181(2)', 'The Commissioner having jurisdiction over a case, where necessitated by the facts of the case, may also register a taxpayer in the prescribed manner.', '13 December 2026'),
 'blogs/sole-proprietorship-registration-faisalabad.html': ('153(7)(i)(i)', 'an individual, having turnover of one hundred million rupees or above in any of the preceding tax years', '13 December 2026'),
 'blogs/sole-proprietorship-registration-sialkot.html': ('154(1)', 'Every authorised dealer in foreign exchange shall, at the time of realisation of foreign exchange proceeds on account of the export of goods by an exporter, deduct tax including advance tax from the proceeds at the rate specified in Division IV of Part III of the First Schedule.', '13 December 2026'),
 'blogs/sole-proprietor-business-loss-carry-forward-pakistan.html': ('57(2)', 'If a loss sustained by a person for a tax year under the head ‘Income from Business’ is not wholly set off under sub-section (1), then the amount of the loss not set off shall be carried forward to the following tax year and applied as specified in sub-section (1) in that year, and so on, but no loss can be carried forward to more than six tax years immediately succeeding the tax year for which the loss was first computed.', '13 December 2026'),
 'blogs/sole-proprietor-bad-debts-written-off-pakistan.html': ('29(2)', 'The amount of the deduction allowed to a person under this section for a tax year shall not exceed the amount of the debt written off in the accounts of the person in the tax year.', '13 December 2026'),
 'blogs/sole-proprietor-closing-stock-valuation-pakistan.html': ('35(6)', 'Where particular items of stock-in-trade are not readily identifiable, a person may account for that stock on the first-in-first-out method or the average-cost method but, once chosen, a stock valuation method may be changed only with the written permission of the Commissioner and in accordance with any conditions that the Commissioner may impose.', '13 December 2026'),
 'blogs/sole-proprietor-cash-vs-accrual-accounting-pakistan.html': ('32(2)', 'Subject to sub-section (3), a company shall account for income chargeable to tax under the head ‘Income from Business’ on an accrual basis, while other persons may account for such income on a cash or accrual basis.', '13 December 2026'),
 'blogs/sole-proprietor-pre-commencement-expenses-pakistan.html': ('25(2)', 'Pre-commencement expenditure shall be amortized on a straight-line basis at the rate specified in Part III of the Third Schedule.', '13 December 2026'),
 'blogs/sole-proprietor-intangibles-software-franchise-pakistan.html': ('24(1)', 'A person shall be allowed an amortisation deduction in accordance with this section in a tax year for the cost of the person’s intangibles – (a) that are wholly or partly used by the person in the tax year in deriving income from business chargeable to tax; and (b) that have a normal useful life exceeding one year.', '13 December 2026'),
 'blogs/sole-proprietor-business-loan-markup-deduction-pakistan.html': ('28(1)(c)', 'any amount incurred by a person in the tax year to a modaraba or a participation term certificate holder for any funds borrowed and used by the person for the purposes of business', '13 December 2026'),
 'blogs/sole-proprietor-commercial-electricity-bill-tax-section-235-pakistan.html': ('235(4)(a)', 'in the case of a taxpayer other than a company, tax collected upto bill amount of three hundred and sixty thousand Rupees per annum shall be treated as minimum tax on the income of such persons and no refund shall be allowed', '13 December 2026'),
 'blogs/sole-proprietor-distributor-retailer-advance-tax-236g-236h-pakistan.html': ('236H(2)', 'Credit for the tax collected under sub-section (1) shall be allowed in computing the tax due by the retailer on the taxable income for the tax year in which the tax was collected.', '13 December 2026'),
 'blogs/sole-proprietor-best-judgment-assessment-section-121-pakistan.html': ('121(1A)', 'For the purposes of making a best judgment assessment under sub-section (1), the Commissioner may determine taxable income on the basis of sectoral benchmark ratios prescribed by the Board.', '13 December 2026'),
 'blogs/sole-proprietor-home-shop-mixed-use-expenses-pakistan.html': ('20(1)', 'Subject to this Ordinance, in computing the income of a person chargeable to tax under the head ‘Income from Business’ for a tax year, a deduction shall be allowed for any expenditure incurred by the person in the year wholly and exclusively for the purposes of business.', '13 December 2026'),
 'blogs/sole-proprietor-selling-business-assets-tax-pakistan.html': ('22(8)', 'Where, in any tax year, a person disposes of a depreciable asset, no depreciation deduction shall be allowed under this section for that year and — (a) if the consideration received exceeds the written down value of the asset at the time of disposal, the excess shall be chargeable to tax in that year under the head ‘Income from Business’; or (b) if the consideration received is less than the written down value of the asset at the time of disposal, the difference shall be allowed as a deduction in computing the person’s income chargeable under the head ‘Income from Business’ for that year', '13 December 2026'),
 'blogs/sole-proprietor-transfer-business-to-children-pakistan.html': ('79(3)', 'Where clause (a), (b), (c), (e) or (f) of sub-section (1) applies, the person acquiring the asset shall be treated as — (a) acquiring an asset of the same character as the person disposing of the asset; and (b) acquiring the asset for a cost equal to the cost of the asset for the person disposing of the asset at the time of the disposal.', '13 December 2026'),
 'blogs/sole-proprietor-business-vehicle-tax-deduction-pakistan.html': ('23(5)(a)', 'In this section, ‘eligible depreciable asset’ means a depreciable asset other than — (a) any road transport vehicle unless the vehicle is plying for hire;', '13 December 2026'),
 'blogs/sole-proprietor-long-term-contracts-section-36-pakistan.html': ('36(2)', 'The percentage of completion of a long-term contract in a tax year shall be determined by comparing the total costs allocated to the contract and incurred before the end of the year with the estimated total contract costs as determined at the commencement of the contract.', '13 December 2026'),
 'blogs/sole-proprietor-provincial-sales-tax-advance-tax-147a-pakistan.html': ('147A(5)', 'A taxpayer who has paid advance tax under this section for a tax year shall be allowed a tax credit for that tax in computing the tax due by the taxpayer on the taxable income of the taxpayer for that year.', '13 December 2026'),
 'blogs/sole-proprietor-speculation-business-loss-pakistan.html': ('58(1)', 'Where a person sustains a loss for a tax year in respect of a speculation business carried on by the person (hereinafter referred to as a ‘speculation loss’), the loss shall be set off only against the income of the person from any other speculation business of the person chargeable to tax for that year.', '13 December 2026'),
 'blogs/sole-proprietor-supply-of-goods-withholding-153-pakistan.html': ('164(1)', 'Every person collecting tax under Division II of this Part or deducting tax from a payment under Division III of this Part or deducting or collecting tax under Chapter XII shall, at the time of collection or deduction of the tax, furnish to the person from whom the tax has been collected or to whom the payment from which tax has been deducted has been made, copies of the Computerized Payment Receipt (CPR) or any other equivalent document along with a certificate setting out the amount of tax collected or deducted and such other particulars as may be prescribed', '13 December 2026'),
 'blogs/sole-proprietor-unpaid-supplier-bills-section-34-pakistan.html': ('34(3)', 'Subject to this Ordinance, an amount shall be payable by a person when all the events that determine liability have occurred and the amount of the liability can be determined with reasonable accuracy.', '13 December 2026'),
 'blogs/sole-proprietor-family-members-salary-pakistan.html': ('85(5)(i)', 'In this section, – (i) ‘relative’ in relation to an individual, means — (a) an ancestor, a descendant of any of the grandparents, or an adopted child, of the individual, or of a spouse of the individual; or (b) a spouse of the individual or of any person specified in clause (a);', '13 December 2026'),
 'blogs/business-removed-from-fbr-iris-profile-sole-proprietor.html': ('181(3)', 'Taxpayers’ registration scheme shall be regulated through the rules to be notified by the Board.', '13 December 2026'),
 'blogs/restore-removed-business-iris-modification-registration-rule-82.html': ('181(1)', 'Every taxpayer including a person selling digitally ordered goods or services from within Pakistan using online marketplace or a courier service, as the case may be, shall apply in the prescribed form and in the prescribed manner for registration.', '13 December 2026'),
 'blogs/business-missing-from-ntn-profile-effects-pakistan.html': ('181AA(1)', 'Notwithstanding anything contained in any law, for the time being in force, any application for commercial or industrial connection of electricity or natural gas, shall not be processed and such connection shall not be provided unless the person applying for electricity or gas connection is registered under section 181.', '13 December 2026'),
 'blogs/file-return-business-removed-iris-profile-pakistan.html': ('181(4)', 'From tax year 2015 and onwards, in case of individuals having Computerized National Identity Card (CNIC) issued by the National Database and Registration Authority, CNIC shall be used as National Tax Number.', '13 December 2026'),
 'blogs/fbr-registration-modified-without-hearing-rule-82-pakistan.html': ('82(4)', 'The Commissioner may, after examining available information, particulars, data or documents, making such inquiry as he may deem necessary and providing reasonable opportunity of being heard to a person, make modifications in registration of a person.', '13 December 2026', RULES),
}

def block(sec, text, checked=CHECKED, law=None):
    if law:
        name, asof, pdf, label = law
        return ('<figure class="ka-law" style="margin:0 0 24px;padding:14px 18px;border-left:4px solid #1e3a8a;background:#f8fafc;border-radius:8px">'
                '<p style="margin:0 0 6px;font-weight:700;color:#1e3a8a;font-size:.9rem">What the law says</p>'
                f'<blockquote cite="{pdf}" style="margin:0;font-style:italic;color:#1E293B;line-height:1.7">“{html.escape(text, quote=False)}”</blockquote>'
                f'<figcaption style="margin-top:8px;font-size:.82rem;color:#475569">{name} {sec}, {asof}. '
                f'Source: <a href="{pdf}" rel="noopener" target="_blank">{label}</a>. Checked {checked}.</figcaption></figure>')
    return ('<figure class="ka-law" style="margin:0 0 24px;padding:14px 18px;border-left:4px solid #1e3a8a;background:#f8fafc;border-radius:8px">'
            '<p style="margin:0 0 6px;font-weight:700;color:#1e3a8a;font-size:.9rem">What the law says</p>'
            f'<blockquote cite="{PDF}" style="margin:0;font-style:italic;color:#1E293B;line-height:1.7">“{html.escape(text, quote=False)}”</blockquote>'
            f'<figcaption style="margin-top:8px;font-size:.82rem;color:#475569">Income Tax Ordinance 2001, section {sec}, as amended up to 30 June 2026. '
            f'Source: <a href="{PDF}" rel="noopener" target="_blank">FBR, Income Tax Ordinance PDF</a>. Checked {checked}.</figcaption></figure>')

def end_of_tldr(t, i):
    """index just after the tldr-box div closes (balanced div count)."""
    j = t.rfind('<div', 0, i)
    depth = 0
    for m in re.finditer(r'<div\b|</div>', t[j:]):
        depth += 1 if m.group(0) != '</div>' else -1
        if depth == 0:
            return j + m.end()
    return -1

def main():
    os.chdir(ROOT)
    done = 0
    for f, v in Q.items():
        sec, text = v[0], v[1]
        t = open(f, encoding='utf-8').read()
        if 'class="ka-law"' in t:
            continue
        i = t.find('class="tldr-box"')
        k = end_of_tldr(t, i) if i >= 0 else -1
        if k < 0:
            m = re.search(r'</h1>', t); k = m.end() if m else -1
        if k < 0:
            print('NO ANCHOR', f); continue
        t = t[:k] + block(sec, text, *v[2:]) + t[k:]
        open(f, 'w', encoding='utf-8').write(t); done += 1
    print('law quotes added:', done)

if __name__ == '__main__':
    main()
