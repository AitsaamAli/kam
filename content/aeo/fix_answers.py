#!/usr/bin/env python3
"""AEO pass (9 Dec 2026): Short answers that were copies of the meta description,
or that quoted outdated rates, become direct answers checked against the Income Tax
Ordinance 2001 (FBR PDF, amended up to 30 June 2026). Also replaces the same outdated
sentences where they repeat in page bodies and FAQ schema. Idempotent.

Verified (ITO text): s.154 + Div IV Part III: 1.25% (FA 2026), minimum tax (s.154(4), FA 2024).
s.154A + Div IVA: 0.25% PSEB IT/ITeS (TY2024-2029), 1% others. s.148 + Part II: 1% / 2% / 5.5%
by Twelfth Schedule Part (3.5% / 6% commercial importers). s.153(1)(b) + Div III: 7% listed
services (incl. advertising other than print/electronic media, engineering incl. architectural),
4% IT/ITeS, 15% independent professionals, 1.5% print/electronic media ads, 14% other.
s.233 + Part IV Div II: 10% advertising agents, 8% life insurance agents < Rs 0.5m, 12% others;
minimum tax (s.233(3)). s.235: commercial electricity bills (Part IV Div IV). s.113: residents
companies, individuals/AOPs with turnover Rs 100m+; 1.25% in other cases (Part I Div IX).
s.111(4): banking-channel remittances up to Rs 5m a tax year, encashed into rupees, bank
certificate. s.182 row 12: concealment penalty = higher of Rs 100,000 or tax sought to be evaded.
s.155(3)(vib): individuals/AOPs paying rent of Rs 1.5m+ a year withhold. s.15A(1)(a): repair
allowance one-fifth of rent. s.37A + Div VII: securities bought from 1 Jul 2024 15% (ATL).
s.156: prize bond 15%, raffle/lottery/quiz 20%, final (s.156(3)). s.92 AOP. s.103 lesser of.
"""
import glob, html, os, re

ROOT = os.path.join(os.path.dirname(__file__), '..', '..')

SA = {
 # profession pages
 'tax-filing-architects-pakistan.html': 'An architect in private practice pays income tax on fees less expenses at the business slab rates, and files a return and wealth statement on IRIS. Under section 153(1)(b), companies and other prescribed persons deduct 15% from fees of architects working independently, and 7% from architectural services billed by a firm. That tax is minimum tax under section 153(3).',
 'tax-filing-engineers-pakistan.html': 'Salaried engineers are taxed through payroll at the salary slab rates. Consulting engineers and firms pay tax on business income, and payers deduct tax under section 153: 7% on engineering services, 15% for software engineers or developers working independently, 4% on IT services, and 7.5% (companies) or 8% (others) on contracts. That deduction is minimum tax under section 153(3).',
 'tax-filing-importers-pakistan.html': 'Customs collects advance income tax on imports under section 148: 1%, 2% or 5.5% of the duty-paid value, depending on the Part of the Twelfth Schedule the goods fall in, and 3.5% or 6% for commercial importers on Part II and III goods. Whether it is adjustable or minimum tax depends on section 148(7) and (7A). Importers still file an annual return on IRIS.',
 'tax-filing-exporters-pakistan.html': 'Banks deduct 1.25% of export proceeds of goods under section 154 (rate raised from 1% by the Finance Act 2026). Since the Finance Act 2024 that tax is minimum tax, not final tax, so exporters file a return on normal rates. IT and IT-enabled services exports are covered by section 154A instead: 0.25% for PSEB-registered exporters, 1% for others.',
 'tax-filing-traders-pakistan.html': 'Traders pay income tax on net profit at the business slab rates, filing a return and wealth statement on IRIS. Tax collected with commercial electricity bills under section 235 is credited in the return. Individuals and AOPs with turnover of Rs 100 million or more also fall under the section 113 minimum tax: 1.25% of turnover for most businesses.',
 'tax-filing-consultants-pakistan.html': 'Consultants pay income tax on fees less business expenses at the slab rates and file on IRIS. When a company or other prescribed person pays the fee, it deducts tax under section 153(1)(b): 14% for most consultancy services, 15% for independent professionals such as accountants, and 4% for IT services. That tax is minimum tax under section 153(3).',
 # IT / agencies
 'ai-business-tax-pakistan.html': 'An AI business selling software or IT services abroad is taxed on export proceeds under section 154A: 0.25% for exporters registered with the Pakistan Software Export Board (tax years 2024 to 2029), 1% otherwise, as final tax unless it opts out under section 154A(3). Local clients deduct 4% on IT services under section 153.',
 'tax-for-automation-businesses-pakistan.html': 'Automation and RPA work sold to foreign clients is taxed as IT services exports under section 154A: 0.25% of proceeds for PSEB-registered exporters (tax years 2024 to 2029), 1% otherwise, as final tax unless the business opts out under section 154A(3). Payments from Pakistani companies carry 4% tax under section 153 for IT services.',
 'digital-marketing-agency-tax-pakistan.html': 'When a Pakistani company pays a digital marketing agency, it deducts tax under section 153(1)(b): 7% on advertising services other than through print or electronic media, 4% on IT services, as minimum tax. Work for foreign clients that counts as IT-enabled services is taxed under section 154A: 0.25% if PSEB-registered, 1% otherwise.',
 # topic blogs with meta-copy answers
 'atl-registration-lahore.html': 'You join FBR\'s Active Taxpayers List (section 181A) by filing your income tax return, with the wealth statement for individuals, on IRIS. A return filed after the due date puts you on the list only after the section 182A surcharge is paid: Rs 25,000 for individuals. We file Lahore returns from Awan Town; salaried returns are Rs 3,500.',
 'blogs/double-taxation-treaty-pakistan.html': 'Pakistan\'s double tax agreements apply under section 107 of the Income Tax Ordinance and override it where they give relief. Where no treaty applies, section 103 gives a resident a foreign tax credit equal to the lesser of the foreign tax paid and the Pakistan tax on that income. Residence is tested under section 82.',
 'blogs/ecommerce-business-registration-checklist-lahore.html': 'A Lahore online seller needs an NTN on IRIS (section 181), sales tax registration with FBR when the Sales Tax Act 1990 requires it, and Punjab Revenue Authority registration if it supplies taxable services from Punjab. It then files an annual income tax return and wealth statement on IRIS.',
 'blogs/filer-benefits-pakistan-2026.html': 'Being on the Active Taxpayers List cuts tax at source: property purchase 1.25% instead of 10.5% to 18.5% (section 236K), property sale 2.75% instead of 11.5% (section 236C), bank profit 20% instead of 40%, and no 0.8% tax on cash withdrawals above Rs 50,000 a day (section 231AB).',
 'blogs/how-to-become-active-filer-pakistan-2026.html': 'Register for an NTN on IRIS, file the income tax return (section 114) and, for individuals, the wealth statement (section 116). FBR then shows you on the Active Taxpayers List under section 181A. The tax year 2026 return was due 31 October 2026; a later return gets you on the list after the Rs 25,000 surcharge under section 182A.',
 'how-to-become-active-taxpayer-pakistan.html': 'To become an active taxpayer, register on IRIS for an NTN (section 181), file your return (section 114) and wealth statement (section 116), and FBR lists you on the Active Taxpayers List (section 181A). If you file after the due date, you join the list once the section 182A surcharge is paid (Rs 25,000 for individuals).',
 'blogs/import-export-tax-pakistan-2026.html': 'Imports carry advance income tax under section 148 at 1%, 2% or 5.5% of the duty-paid value, by Part of the Twelfth Schedule (3.5% or 6% for commercial importers). Goods exports carry 1.25% under section 154, now minimum tax. IT and IT-enabled services exports carry 0.25% (PSEB-registered) or 1% under section 154A.',
 'blogs/income-tax-exemptions-pakistan-2026.html': 'Income tax exemptions are listed in the Second Schedule of the Income Tax Ordinance: Part I exempts specific income, Parts II and III give reduced rates and credits, and Part IV exempts persons from specific provisions. There is no blanket exemption for IT exports any more: section 154A taxes them at 0.25% or 1%.',
 'blogs/minimum-tax-section-113-pakistan.html': 'Section 113 minimum tax applies to resident companies, permanent establishments of non-resident companies, and individuals and AOPs with turnover of Rs 100 million or more. If tax on income is lower than the turnover percentage in Division IX of Part I of the First Schedule (1.25% in most cases), the minimum tax is payable instead.',
 'blogs/minimum-tax-turnover-pakistan.html': 'Minimum tax on turnover under section 113 bites when losses, exemptions, credits or allowances bring a person\'s tax below the turnover rate: 1.25% for most businesses, with lower rates for listed sectors in Division IX of Part I of the First Schedule. It covers companies and individuals or AOPs with turnover of Rs 100 million or more.',
 'blogs/overseas-pakistani-property-tax-pakistan.html': 'An overseas Pakistani buying property pays advance tax under section 236K: 1.25% of FBR value if on the Active Taxpayers List, 10.5% to 18.5% if not. The seller pays 2.75% or 11.5% under section 236C. Section 114C restrictions on ineligible persons do not apply to non-residents.',
 'blogs/partnership-firm-tax-pakistan.html': 'A partnership firm is an association of persons (AOP): under section 92 it is taxed separately from its partners, and a partner\'s share of profit after the AOP has paid tax is exempt. A company partner\'s share is taxed separately at company rates, and partners\' shares are not exempt in an AOP with turnover of Rs 300 million or more without audited accounts.',
 'blogs/property-purchase-pakistan-dubai-pakistanis.html': 'Pakistanis in the UAE buying property in Pakistan pay advance tax under section 236K on the FBR value: 1.25% if on the Active Taxpayers List, 10.5% to 18.5% if not. Filing a return, even from abroad, gets you on the list. The section 114C restrictions on ineligible persons do not apply to non-residents.',
 'blogs/remittance-tax-pakistan-2026.html': 'Money sent home by family is not income. Under section 111(4), remittances through normal banking channels up to Rs 5 million a tax year, encashed into rupees by a scheduled bank with its certificate, cannot be treated as unexplained income; exchange companies and money transfer operators count as banking channels. Hundi and hawala do not.',
 'blogs/rental-income-tax-pakistan-2026.html': 'Rent is taxed under the head Income from Property. Section 15A allows deductions including a repair allowance of one-fifth of the rent, insurance, local taxes and profit on loans used for the property. Tenants that are prescribed persons under section 155, including individuals and AOPs paying rent of Rs 1.5 million or more a year, deduct tax from the rent.',
 'blogs/section-7e-tax-pakistan.html': 'Section 7E, the tax on deemed income of 5% of the value of certain immovable property, was omitted by the Finance Act 2026. Returns for tax years before the omission apply it as the law then stood. Property is still shown in the wealth statement under section 116.',
 'blogs/tax-on-dividend-income-pakistan.html': 'Dividends are taxed under section 5 and deducted at source under section 150: 15% in most cases, 7.5% on certain pass-through dividends of independent power producers. The rate is higher for persons not on the Active Taxpayers List (Tenth Schedule). The tax deducted is generally a final tax on the dividend.',
 'blogs/tax-on-inheritance-pakistan.html': 'Pakistan has no inheritance tax. Under section 79, an asset passing on death is not treated as a disposal, so no capital gains tax arises on inheriting it. The heir shows the asset in the wealth statement (section 116), and tax applies later only on income from it or a gain when it is sold.',
 'blogs/tax-on-prize-bonds-pakistan-2026.html': 'Under section 156, the payer deducts 15% of a prize bond or crossword prize, and 20% of winnings from a raffle, lottery, quiz or sales promotion. The tax deducted is final tax on that prize (section 156(3)), so no further tax is due, but the winnings still go in the return and wealth statement.',
 'blogs/tax-on-savings-certificates-pakistan-2026.html': 'Profit on National Savings certificates is profit on debt. The payer deducts 20% if you are on the Active Taxpayers List and 40% if not (section 151). For individuals, section 7B taxes profit up to Rs 5 million separately at that rate, so the deduction is usually the final tax; above Rs 5 million normal rates apply.',
 'blogs/tax-planning-tips-pakistan-2026.html': 'Legal tax planning in Pakistan means claiming what the Income Tax Ordinance allows: business expenses under section 20, depreciation under section 22, tax credits for charitable donations (section 61) and approved pension fund contributions (section 63), and credit for all tax deducted at source. Staying on the Active Taxpayers List avoids higher withholding rates.',
 'brand-name-registration-guide-pakistan.html': 'A brand name is protected in Pakistan by registering it as a trade mark with the Intellectual Property Organization of Pakistan (IPO-Pakistan) under the Trade Marks Ordinance 2001. The steps are a search, the application in the right class, examination, advertisement in the Trade Marks Journal for opposition, and registration.',
 'logo-registration-process-pakistan.html': 'A logo is registered as a trade mark with IPO-Pakistan under the Trade Marks Ordinance 2001: search, file in the relevant class, examination, publication in the Trade Marks Journal for opposition, then the registration certificate. The artwork can also be registered as an artistic work under the Copyright Ordinance 1962.',
 'business-compliance-checklist-pakistan.html': 'A business in Pakistan needs an NTN (section 181), an annual return (section 114), withholding tax deducted and reported in statements (section 165), sales tax registration where the Sales Tax Act 1990 or a provincial services law requires it, and, for companies, SECP filings. Employers also register with EOBI and the provincial social security institution.',
 'documents-income-tax-return-pakistan.html': 'For a return you need your CNIC and IRIS login, salary certificate or business accounts, bank statements and certificates of tax deducted (profit, cash withdrawals, utilities), property and vehicle documents, and records of foreign remittances. Individuals also file a wealth statement (section 116) listing assets, liabilities and how they changed during the year.',
 'eobi-registration-guide-pakistan.html': 'EOBI runs the old-age pension scheme under the Employees\' Old-Age Benefits Act 1976. A covered employer registers its establishment and employees with EOBI and pays monthly contributions; registered employees qualify for old-age pension and other benefits. This is separate from FBR tax registration.',
 'freelancer-filer-pakistan.html': 'A freelancer becomes a filer by registering on IRIS, filing the return (section 114) and wealth statement (section 116), and appearing on the Active Taxpayers List. Foreign earnings from IT and IT-enabled services carry 0.25% tax under section 154A if registered with PSEB (tax years 2024 to 2029), 1% otherwise; there is no separate IT export exemption.',
 'kpra-registration-guide-pakistan.html': 'The Khyber Pakhtunkhwa Revenue Authority (KPRA) collects sales tax on services in Khyber Pakhtunkhwa. A service provider operating in KP registers with KPRA online, then files returns there. KPRA registration is separate from FBR income tax and federal sales tax registration.',
 'pra-registration-guide-pakistan.html': 'If you provide a taxable service from an office or place of business in Punjab, section 25 of the Punjab Sales Tax on Services Act 2012 requires registration with the Punjab Revenue Authority. PRA charges no fee (Registration Rules 2012, rule 15). We file it on PRA\'s portal for a fixed Rs 5,000.',
 'srb-registration-guide-pakistan.html': 'The Sindh Revenue Board (SRB) collects sales tax on services in Sindh under the Sindh Sales Tax on Services Act 2011. A service provider in Sindh registers with SRB online and then files returns there. SRB registration is separate from FBR income tax and federal sales tax registration.',
 'social-security-registration-pakistan.html': 'Employee social security in Pakistan is run by provincial institutions, such as PESSI in Punjab and SESSI in Sindh. An employer covered by the provincial law registers the establishment and its workers and pays monthly contributions, which give workers medical care and cash benefits. It is separate from EOBI and FBR registration.',
 'salaried-person-tax-return-pakistan.html': 'A salaried person files on IRIS: log in, open the return form for the tax year, enter salary and tax deducted from the employer\'s certificate, add other income and tax deducted, then complete the wealth statement (section 116) and submit. Tax year 2027 salary slabs run from 0% up to Rs 600,000 to 35% above Rs 7 million.',
 'tax-audit-consultant-lahore.html': 'An FBR audit starts when a return is selected by the Commissioner (section 177) or by FBR\'s random selection (section 214C). We prepare the records required under section 174, reconcile bank statements with the return and wealth statement, and reply to each notice before its due date from our Lahore office in Awan Town.',
 'tax-audit-preparation-checklist-pakistan.html': 'FBR selects returns for audit under section 177 (Commissioner) or section 214C (FBR). Prepare by keeping the records section 174 requires, reconciling bank statements with declared income and the wealth statement, collecting certificates of tax deducted, and answering every notice in writing by its due date. An audit can lead to an amended assessment under section 122.',
 'tax-audit-preparation-checklist.html': 'Before an FBR audit under section 177 or 214C, gather the records required by section 174: accounts, invoices, bank statements, tax deduction certificates and asset documents. Reconcile them with the return and wealth statement, explain any differences in writing, and reply by each notice\'s due date. The audit can end in an amended assessment under section 122.',
 'tax-benefits-filer-pakistan.html': 'Active filers pay less tax at source: 1.25% instead of 10.5% to 18.5% when buying property (section 236K), 2.75% instead of 11.5% when selling (section 236C), 20% instead of 40% on bank profit, and nothing under section 231AB on cash withdrawals, which costs non-filers 0.8% above Rs 50,000 a day.',
 'tax-deductions-business-pakistan-2026.html': 'A business deducts expenses incurred wholly and exclusively to earn its income (section 20), such as salaries, rent and utilities, plus depreciation (section 22) and initial allowance (section 23) on assets. Section 21 lists expenses that are not allowed. Keep bills and bank records for every claim.',
 'tax-on-commercial-property-pakistan.html': 'Rent from a shop or office is taxed under Income from Property, after section 15A deductions such as the one-fifth repair allowance. Tenants that are prescribed persons under section 155, including individuals and AOPs paying Rs 1.5 million or more a year, deduct tax from the rent. Sale carries 2.75% (ATL) or 11.5% under section 236C.',
 'tax-penalties-in-pakistan.html': 'Late filing under section 182 costs the higher of 0.1% of tax payable or Rs 1,000 a day, with a minimum of Rs 10,000 (mainly salaried) or Rs 50,000 and a maximum of 200% of tax payable. Concealed income draws a penalty of Rs 100,000 or the tax sought to be evaded, whichever is higher. Late filers also pay the section 182A surcharge to join the ATL.',
 'wealth-statement-consultant-lahore.html': 'Every individual filing a return also files a wealth statement under section 116, listing assets, liabilities and a reconciliation of the change in net assets with income and expenses. It can be revised under section 116(3). We prepare and reconcile wealth statements in Lahore from our Awan Town office.',
 # wrong-figure short answers
 'blogs/import-tax-customs-duty-pakistan-2026.html': 'Imports carry customs duty by HS code, regulatory duty where notified, 18% sales tax, and advance income tax under section 148: 1%, 2% or 5.5% of the duty-paid value depending on the Part of the Twelfth Schedule, and 3.5% or 6% for commercial importers. All are paid at the port before clearance through WeBOC.',
 'blogs/insurance-agent-commission-tax-pakistan.html': 'Insurance commission falls under section 233. The rate is 8% for life insurance agents whose commission is less than Rs 0.5 million a year and 12% for other agents (Part IV, Division II of the First Schedule), higher for persons not on the Active Taxpayers List. The tax is minimum tax on that commission (section 233(3)).',
 'blogs/tax-for-commission-agents-pakistan.html': 'When a government, company or AOP pays brokerage or commission, it deducts tax under section 233: 10% for advertising agents, 8% for life insurance agents earning under Rs 0.5 million a year, and 12% for others. This tax is minimum tax on the commission (section 233(3)), so it is not refunded, though the return is still filed.',
 'blogs/interior-designer-architect-tax-pakistan.html': 'Payers deduct tax under section 153(1)(b) from design fees: 15% for architects and other independent professionals working independently, 7% for engineering and architectural services billed by a firm, and 14% for other services such as interior design. Rates are higher for persons not on the Active Taxpayers List. The tax is minimum tax under section 153(3).',
 'blogs/property-stamp-duty-tax-pakistan-2026.html': 'A property transfer carries provincial stamp duty and, where applicable, capital value tax, plus FBR advance tax: the seller pays 2.75% under section 236C (11.5% if not on the Active Taxpayers List) and the buyer pays 1.25% of FBR value under section 236K (10.5% to 18.5% if not on the list).',
 'blogs/tax-for-property-investors-pakistan-2026.html': 'Property bought from 1 July 2024 is taxed on gain at 15% for persons on the Active Taxpayers List; earlier purchases go by holding period (plots exempt after 6 years, constructed property after 4, flats after 2). Advance tax is 2.75% on sale (section 236C) and 1.25% on purchase (section 236K) for filers, much higher for others.',
 'blogs/tax-for-stock-investors-pakistan-2026.html': 'Gains on listed shares bought from 1 July 2024 are taxed at 15% for persons on the Active Taxpayers List, whatever the holding period (section 37A); shares bought from July 2022 to June 2024 go from 15% down to 0% after six years. Dividends carry 15% in most cases. NCCPL computes and collects the capital gains tax.',
 'blogs/tax-on-rental-income-pakistan-2026.html': 'Rental income is taxed after the section 15A deductions, which include a repair allowance of one-fifth of the rent (actual repairs are not deducted on top), insurance, local taxes and loan profit. Tenants that are prescribed persons under section 155, including individuals and AOPs paying Rs 1.5 million or more a year, deduct tax from the rent.',
}

# exact sentence replacements, applied in every HTML page (body and JSON-LD)
REPL = [
 ('Concealment of income under Section 111 attracts 35% tax + 100% penalty (effectively 70% of concealed amount)',
  'Concealed income added under Section 111 is taxed at normal rates, and Section 182 adds a penalty of Rs 100,000 or the tax sought to be evaded, whichever is higher'),
 ("Section 7E taxes 5% of a property's FBR value as deemed income at 20% — an effective ~1% annual tax on value, with one self-occupied house exempt",
  'Section 7E (tax on deemed income from property) was omitted by the Finance Act 2026'),
 ("Section 7E taxes 5% of a property's FBR value as deemed income at 20% — an effective ~1% annual tax on value",
  'Section 7E (tax on deemed income from property) was omitted by the Finance Act 2026'),
 ('Capital gains tax on sale runs 15% down to 0% by holding period (exempt beyond 6 years); non-filers pay double at every bracket',
  'Capital gains tax: property bought from 1 July 2024 is taxed at 15% (ATL); earlier purchases go by holding period, down to 0%'),
 ('Capital gains tax runs 15% down to 0% by holding period (exempt beyond 6 years); non-filers pay double at every bracket',
  'Capital gains tax: property bought from 1 July 2024 is taxed at 15% (ATL); earlier purchases go by holding period, down to 0%'),
 ('For most goods exporters, 1% WHT under Section 154 is the final tax on export proceeds. For IT and software service exporters, income from registered export contracts is exempt from income tax. Specific schemes and conditions apply - consult Kamboh Associates for your export category.',
  'No. Goods exporters have 1.25% deducted under Section 154, which since the Finance Act 2024 is minimum tax, so the return applies normal rates. IT and IT-enabled services exporters pay 0.25% (PSEB-registered) or 1% under Section 154A as final tax unless they opt out.'),
 ('As a carpet exporter, your bank deducts 1% WHT under Section 154 at the time of realizing export proceeds. You can opt for this 1% as your final tax (no further return calculation needed for export income) or include export income in your normal return.',
  'As a carpet exporter, your bank deducts 1.25% under Section 154 when it realises export proceeds (1% before the Finance Act 2026). Since the Finance Act 2024 this is minimum tax, not final tax, so export income goes in your return at normal rates and the 1.25% is the floor.'),
 ('Freelancer income from exports is subject to 1% WHT under Section 154, which is the final tax on that income.',
  'Foreign earnings from IT and IT-enabled services carry 0.25% (PSEB-registered) or 1% under Section 154A, final tax unless you opt out.'),
 ('Deduct 7.5% WHT under Section 153.', 'Deduct tax under Section 153 at the rate for the payment (for services: 4% IT, 7% listed services, 14% others).'),
 ('they are legally required to deduct <strong>7.5% WHT under Section 153</strong> before making payment (for services). This means if a company owes you Rs. 100,000, they pay you Rs. 92,500 and deposit Rs. 7,500 to FBR on your behalf.',
  'they are legally required to deduct tax under <strong>Section 153(1)(b)</strong> before making payment: 4% for IT and IT-enabled services, 15% for software engineers or developers working independently, 14% for most other services. On a Rs. 100,000 IT services invoice, they pay you Rs. 96,000 and deposit Rs. 4,000 to FBR on your behalf.'),
 ('Remittances received through banking channels are exempt from income tax under Section 111(4)',
  'Under Section 111(4), banking-channel remittances up to Rs 5 million a tax year (encashed in rupees, with the bank certificate) cannot be treated as unexplained income'),
 ('Remittances from Gulf received through banking channels (Hundi is illegal) — fully exempt from Pakistan income tax under Section 111(4) of the Income Tax Ordinance 2001',
  'Family remittances from the Gulf are not income; under Section 111(4), banking-channel remittances up to Rs 5 million a tax year, encashed in rupees with the bank certificate, cannot be treated as unexplained income (Hundi does not qualify)'),
 ('Foreign remittances received in Pakistan through the official banking system (bank transfer, exchange company, Western Union) are exempt from income tax under Section 111(4) of the Income Tax Ordinance 2001. You will not pay any FBR income tax on your son\'s Saudi Arabia remittances.',
  'Family support sent from abroad is not income, so there is no income tax on it. Under Section 111(4), remittances through banks, exchange companies or money transfer operators up to Rs 5 million a tax year, encashed in rupees with the bank certificate, cannot be treated as unexplained income.'),
 ('Remittances are exempt from income tax when received through banking channels (Section 111(4)).',
  'Family remittances are not income, and under Section 111(4) banking-channel remittances up to Rs 5 million a tax year, encashed in rupees with the bank certificate, cannot be treated as unexplained income.'),
 ('Foreign remittances received in Pakistani bank accounts are not taxable in Pakistan — they are exempt under Section 111(4) if received through banking channels',
  'Family remittances are not income; under Section 111(4), banking-channel remittances up to Rs 5 million a tax year, encashed in rupees with the bank certificate, cannot be treated as unexplained income'),
 ('Foreign remittances received in Pakistan through official banking channels are exempt from income tax under Section 111(4) of the Income Tax Ordinance 2001. You will not pay tax on your brother\'s remittances.',
  'Family support from a brother abroad is not income, so no income tax is due on it. Under Section 111(4), banking-channel remittances up to Rs 5 million a tax year, encashed in rupees with the bank certificate, cannot be treated as unexplained income.'),
 ('— exempt from Pakistan income tax under Section 111(4)',
  '— family remittances are not income, and under Section 111(4) banking-channel remittances up to Rs 5 million a tax year (encashed in rupees, with the bank certificate) cannot be treated as unexplained income'),
 ('Foreign remittances received in Pakistan through the official banking system (bank transfer, ACE Money Transfer, Western Union, Transfast) are fully exempt from income tax under Section 111(4) of the Income Tax Ordinance 2001. You will not pay any FBR income tax on your son\'s UK remittances.',
  'Family support from abroad is not income, so no income tax is due on it. Under Section 111(4), remittances through banks or money transfer operators up to Rs 5 million a tax year, encashed in rupees with the bank certificate, cannot be treated as unexplained income.'),
 ('Foreign exchange remitted into Pakistan through normal banking channels cannot be asked about under Section 111 — FBR cannot question the source of remittance received through official banking channels.',
  'Under Section 111(4), foreign exchange remitted through normal banking channels up to Rs 5 million a tax year, encashed in rupees by a scheduled bank with its certificate, cannot be treated as unexplained income.'),
 ('Section 111(4) allows FBR to treat unexplained foreign assets as income taxable at 100% of asset value plus 100% penalty.',
  'Under Section 111, FBR can add unexplained foreign assets or income to taxable income, and Section 182 adds a penalty of Rs 100,000 or the tax sought to be evaded, whichever is higher.'),
 ('Failure to declare foreign accounts and their income can result in penalties of up to 100% of asset value under Section 111(4).',
  'Undeclared foreign accounts and income can be added under Section 111, with a Section 182 penalty of Rs 100,000 or the tax sought to be evaded, whichever is higher.'),
 ('Intentional concealment of income is treated under Section 111 at 35% tax + 100% penalty.',
  'Concealed income is added under Section 111 and taxed at normal rates, and Section 182 adds a penalty of Rs 100,000 or the tax sought to be evaded, whichever is higher.'),
 ('Design fees, PCATP membership, studio expenses, 7.5% WHT, FBR IRIS tax filing.',
  'Design fees, PCATP membership, studio expenses, 15% WHT, FBR IRIS tax filing.'),
 ('<h3>9. Prize Bonds Below Rs. 40,000</h3>', '<h3>9. Prize Bonds: Final Tax at Source</h3>'),
 ('<p>Prize bond winnings of Rs. 40,000 or less are exempt from WHT and income tax. Above Rs. 40,000, WHT at 15% (filer) or 30% (<a href="https://kambohassociates.com/filer-vs-nonfiler-pakistan" title="non-filer tax rates">non-filer</a>) applies as final tax.</p>',
  '<p>Prize bond winnings are not exempt, but the 15% deducted under Section 156 (20% on raffles, lotteries and quizzes) is final tax, so nothing more is due on them. The rate is higher for a <a href="https://kambohassociates.com/filer-vs-nonfiler-pakistan" title="non-filer tax rates">non-filer</a> (Tenth Schedule).</p>'),
 ('<td>Gross amount received; may be exempt under Section 111(4) if explained</td>',
  '<td>Family support is not income: show it in the wealth statement (Section 111(4) protects banking-channel remittances up to Rs 5 million a tax year)</td>'),
 ('are protected from source-of-funds questioning under Section 111(4), as covered above.',
  'are protected from source-of-funds questioning under Section 111(4) up to Rs 5 million a tax year, as covered above.'),
]

def set_answer(t, ans):
    i = t.find('class="tldr-box"')
    if i < 0:
        return t, False
    j = t.find('Short answer', i)
    if j < 0 or j - i > 3000:
        return t, False
    m = re.compile(r'(<p\b[^>]*>)(.*?)(</p>)', re.S).search(t, j)
    if not m or m.start() - j > 400:
        return t, False
    new = html.escape(ans, quote=False)
    if m.group(2) == new:
        return t, False
    return t[:m.start(2)] + new + t[m.end(2):], True

def main():
    os.chdir(ROOT)
    files = [f for f in glob.glob('*.html') + glob.glob('blogs/*.html') + glob.glob('news/*.html')]
    changed = set(); miss = []
    for f, ans in SA.items():
        t = open(f, encoding='utf-8').read()
        t2, ok = set_answer(t, ans)
        if ok:
            open(f, 'w', encoding='utf-8').write(t2); changed.add(f)
        elif ans and html.escape(ans, quote=False) not in t:
            miss.append(f)
    hits = {}
    for f in files:
        t = open(f, encoding='utf-8').read(); t0 = t
        for old, new in REPL:
            if old in t:
                t = t.replace(old, new); hits[old] = hits.get(old, 0) + 1
        if t != t0:
            open(f, 'w', encoding='utf-8').write(t); changed.add(f)
    print('changed', len(changed), 'pages; short answers missed:', miss)
    for old, _ in REPL:
        print(f'{hits.get(old, 0):3d}  {old[:70]}')

if __name__ == '__main__':
    main()
