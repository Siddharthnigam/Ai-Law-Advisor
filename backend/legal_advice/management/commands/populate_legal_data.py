from django.core.management.base import BaseCommand
from legal_advice.models import LegalCategory, LegalSection


class Command(BaseCommand):
    """
    Management command to populate initial legal categories and sections
    Usage: python manage.py populate_legal_data
    """
    
    help = 'Populate database with initial legal categories and sections'
    
    def handle(self, *args, **options):
        self.stdout.write('Starting to populate legal data...')
        
        # Legal categories with descriptions
        categories_data = {
            'CRIMINAL_LAW': {
                'description': 'Laws dealing with crimes and their punishments, including theft, assault, murder, and other criminal offenses.'
            },
            'CIVIL_LAW': {
                'description': 'Laws governing disputes between individuals or entities, including personal injury, negligence, and liability cases.'
            },
            'FAMILY_LAW': {
                'description': 'Laws relating to family relationships, including divorce, child custody, adoption, and domestic relations.'
            },
            'EMPLOYMENT_LAW': {
                'description': 'Laws governing workplace relationships, including discrimination, wrongful termination, wages, and worker rights.'
            },
            'CONTRACT_LAW': {
                'description': 'Laws governing agreements between parties, including breach of contract, terms, and enforcement.'
            },
            'PROPERTY_LAW': {
                'description': 'Laws relating to real estate and personal property, including ownership, landlord-tenant relationships, and property rights.'
            },
            'CONSUMER_PROTECTION': {
                'description': 'Laws protecting consumers from unfair business practices, fraud, and defective products.'
            },
            'IMMIGRATION_LAW': {
                'description': 'Laws governing immigration status, visas, citizenship, and deportation proceedings.'
            },
            'TAX_LAW': {
                'description': 'Laws relating to taxation, including income tax, audits, penalties, and tax compliance.'
            },
            'CONSTITUTIONAL_LAW': {
                'description': 'Laws relating to constitutional rights, government powers, and fundamental freedoms.'
            }
        }
        
        # Create categories
        for category_name, data in categories_data.items():
            category, created = LegalCategory.objects.get_or_create(
                name=category_name,
                defaults={'description': data['description']}
            )
            if created:
                self.stdout.write(f'Created category: {category.get_name_display()}')
            else:
                self.stdout.write(f'Category already exists: {category.get_name_display()}')
        
        # Legal sections data
        sections_data = {
            'CRIMINAL_LAW': [
                {
                    'title': 'Theft and Larceny',
                    'section_number': 'PC-484',
                    'description': 'Unlawfully taking another person\'s property with intent to permanently deprive them of it.',
                    'penalties': 'Misdemeanor: Up to 1 year in jail and $1,000 fine. Felony: 1-3 years in prison for grand theft.',
                    'examples': 'Shoplifting, pickpocketing, stealing a bicycle, embezzlement'
                },
                {
                    'title': 'Assault and Battery',
                    'section_number': 'PC-240',
                    'description': 'Assault is an attempt to commit battery. Battery is unlawful touching of another person.',
                    'penalties': 'Simple assault: Up to 6 months in jail. Aggravated assault: 2-4 years in prison.',
                    'examples': 'Threatening to hit someone, actual physical contact, fighting'
                },
                {
                    'title': 'Drug Possession',
                    'section_number': 'HS-11350',
                    'description': 'Unlawful possession of controlled substances without a valid prescription.',
                    'penalties': 'Misdemeanor: Up to 1 year in jail. Treatment programs may be available.',
                    'examples': 'Possession of cocaine, heroin, methamphetamine, prescription drugs without prescription'
                }
            ],
            'CIVIL_LAW': [
                {
                    'title': 'Personal Injury Negligence',
                    'section_number': 'CC-1714',
                    'description': 'Failure to exercise reasonable care resulting in harm to another person.',
                    'penalties': 'Monetary damages for medical expenses, lost wages, pain and suffering.',
                    'examples': 'Car accidents, slip and fall, medical malpractice, dog bites'
                },
                {
                    'title': 'Property Damage',
                    'section_number': 'CC-3333',
                    'description': 'Compensation for damage to real or personal property caused by another\'s negligence.',
                    'penalties': 'Repair costs, replacement value, loss of use damages.',
                    'examples': 'Vehicle damage, property destruction, vandalism'
                }
            ],
            'FAMILY_LAW': [
                {
                    'title': 'Child Custody',
                    'section_number': 'FC-3020',
                    'description': 'Legal and physical custody arrangements for minor children.',
                    'penalties': 'Court-ordered custody schedules, child support obligations.',
                    'examples': 'Joint custody, sole custody, visitation rights, custody modifications'
                },
                {
                    'title': 'Divorce Proceedings',
                    'section_number': 'FC-2320',
                    'description': 'Legal dissolution of marriage including property division and support.',
                    'penalties': 'Division of assets and debts, spousal support, attorney fees.',
                    'examples': 'No-fault divorce, contested divorce, legal separation'
                },
                {
                    'title': 'Domestic Violence',
                    'section_number': 'FC-6200',
                    'description': 'Protection from abuse by family or household members.',
                    'penalties': 'Restraining orders, criminal charges, mandatory counseling.',
                    'examples': 'Physical abuse, emotional abuse, stalking, harassment'
                }
            ],
            'EMPLOYMENT_LAW': [
                {
                    'title': 'Wrongful Termination',
                    'section_number': 'LC-2922',
                    'description': 'Illegal firing of an employee in violation of law or public policy.',
                    'penalties': 'Reinstatement, back pay, front pay, punitive damages.',
                    'examples': 'Firing for filing workers\' comp claim, whistleblowing, discrimination'
                },
                {
                    'title': 'Wage and Hour Violations',
                    'section_number': 'LC-510',
                    'description': 'Failure to pay proper wages, overtime, or provide required breaks.',
                    'penalties': 'Unpaid wages, overtime pay, penalties, attorney fees.',
                    'examples': 'Unpaid overtime, missed meal breaks, minimum wage violations'
                },
                {
                    'title': 'Workplace Discrimination',
                    'section_number': 'GC-12900',
                    'description': 'Unfair treatment based on protected characteristics.',
                    'penalties': 'Monetary damages, injunctive relief, attorney fees.',
                    'examples': 'Race, gender, age, disability, religious discrimination'
                }
            ],
            'CONTRACT_LAW': [
                {
                    'title': 'Breach of Contract',
                    'section_number': 'CC-3300',
                    'description': 'Failure to perform obligations under a valid contract.',
                    'penalties': 'Compensatory damages, consequential damages, specific performance.',
                    'examples': 'Non-payment, failure to deliver goods, breach of service agreement'
                },
                {
                    'title': 'Contract Formation',
                    'section_number': 'CC-1550',
                    'description': 'Requirements for valid contracts: offer, acceptance, consideration.',
                    'penalties': 'Contract may be void or unenforceable.',
                    'examples': 'Oral vs written contracts, capacity to contract, illegal contracts'
                }
            ],
            'PROPERTY_LAW': [
                {
                    'title': 'Landlord-Tenant Disputes',
                    'section_number': 'CC-1940',
                    'description': 'Rights and obligations of landlords and tenants.',
                    'penalties': 'Eviction, damages, rent withholding, habitability repairs.',
                    'examples': 'Non-payment of rent, habitability issues, illegal eviction'
                },
                {
                    'title': 'Property Ownership',
                    'section_number': 'CC-798',
                    'description': 'Rights of property owners and boundary disputes.',
                    'penalties': 'Injunctive relief, monetary damages, quiet title.',
                    'examples': 'Boundary disputes, easements, title defects'
                }
            ],
            'CONSUMER_PROTECTION': [
                {
                    'title': 'Unfair Business Practices',
                    'section_number': 'BPC-17200',
                    'description': 'Protection from fraudulent, unfair, or deceptive business practices.',
                    'penalties': 'Restitution, injunctive relief, civil penalties.',
                    'examples': 'False advertising, bait and switch, price gouging'
                },
                {
                    'title': 'Product Liability',
                    'section_number': 'CC-1792',
                    'description': 'Manufacturer liability for defective products.',
                    'penalties': 'Replacement, repair, refund, damages for injuries.',
                    'examples': 'Defective automobiles, dangerous products, warranty breaches'
                }
            ],
            'IMMIGRATION_LAW': [
                {
                    'title': 'Deportation Defense',
                    'section_number': 'INA-240',
                    'description': 'Proceedings to remove non-citizens from the United States.',
                    'penalties': 'Removal from US, bars to re-entry, detention.',
                    'examples': 'Criminal convictions, visa violations, unlawful presence'
                },
                {
                    'title': 'Visa Applications',
                    'section_number': 'INA-214',
                    'description': 'Applications for temporary and permanent visas.',
                    'penalties': 'Visa denial, bars to future applications.',
                    'examples': 'Tourist visas, work visas, family-based petitions'
                }
            ],
            'TAX_LAW': [
                {
                    'title': 'Tax Evasion',
                    'section_number': 'IRC-7201',
                    'description': 'Willful attempt to evade or defeat tax obligations.',
                    'penalties': 'Criminal prosecution, fines up to $250,000, 5 years prison.',
                    'examples': 'Unreported income, false deductions, hidden assets'
                },
                {
                    'title': 'Tax Audits',
                    'section_number': 'IRC-7602',
                    'description': 'IRS examination of tax returns and supporting documents.',
                    'penalties': 'Additional taxes, penalties, interest charges.',
                    'examples': 'Random audits, targeted examinations, document requests'
                }
            ],
            'CONSTITUTIONAL_LAW': [
                {
                    'title': 'First Amendment Rights',
                    'section_number': 'CONST-1A',
                    'description': 'Freedom of speech, religion, press, assembly, and petition.',
                    'penalties': 'Injunctive relief, monetary damages under Section 1983.',
                    'examples': 'Free speech violations, religious discrimination, press freedom'
                },
                {
                    'title': 'Fourth Amendment Rights',
                    'section_number': 'CONST-4A',
                    'description': 'Protection from unreasonable searches and seizures.',
                    'penalties': 'Exclusion of evidence, civil rights lawsuits.',
                    'examples': 'Illegal searches, warrantless arrests, privacy violations'
                }
            ]
        }
        
        # Create sections
        sections_created = 0
        for category_name, sections in sections_data.items():
            try:
                category = LegalCategory.objects.get(name=category_name)
                for section_data in sections:
                    section, created = LegalSection.objects.get_or_create(
                        category=category,
                        section_number=section_data['section_number'],
                        defaults={
                            'title': section_data['title'],
                            'description': section_data['description'],
                            'penalties': section_data['penalties'],
                            'examples': section_data['examples']
                        }
                    )
                    if created:
                        sections_created += 1
                        self.stdout.write(f'Created section: {section.title}')
            except LegalCategory.DoesNotExist:
                self.stdout.write(f'Category {category_name} not found, skipping sections')
        
        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully populated legal data! '
                f'Created {len(categories_data)} categories and {sections_created} sections.'
            )
        )