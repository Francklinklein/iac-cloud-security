# Contributing to IAC Cloud Security

Thank you for your interest in contributing! This document provides guidelines for contributing to the project.

## Code of Conduct

Be respectful, inclusive, and professional in all interactions.

## Getting Started

1. **Fork the repository**
   ```bash
   git clone https://github.com/YOUR-USERNAME/iac-cloud-security.git
   ```

2. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Set up development environment**
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

## Development Workflow

### Code Style
- Follow PEP 8 conventions
- Use Black for formatting
- Use flake8 for linting

```bash
black scripts/ *.py
flake8 scripts/
```

### Commit Messages
- Use clear, descriptive messages
- Format: `feat:`, `fix:`, `docs:`, `test:`, `refactor:`
- Example: `feat: add fairness bias detection for age groups`

### Testing
- Write tests for new features
- Ensure existing tests pass
- Test RGPD compliance impacts

```bash
pytest tests/
```

## Pull Request Process

1. **Before submitting:**
   - Update documentation
   - Add tests for new features
   - Format code with Black
   - Run flake8 linter
   - Test locally

2. **Create PR:**
   - Clear title and description
   - Reference related issues
   - List changes made
   - Note any breaking changes

3. **Review:**
   - Address reviewer feedback
   - Ensure CI/CD passes
   - Maintain code quality

## Security Considerations

When contributing, consider:
- RGPD compliance
- Encryption practices
- Access control
- Sensitive data handling
- Audit trail logging

## Areas for Contribution

### High Priority
- Improve fairness metrics
- Add more explainability techniques
- Enhance cost monitoring
- Expand access control scenarios

### Medium Priority
- Documentation improvements
- Code optimization
- Additional tests
- Example notebooks

### Documentation
- Improve README clarity
- Add troubleshooting guide
- Create tutorials
- Expand API documentation

## Questions?

- Check [issues](https://github.com/YOUR-USERNAME/iac-cloud-security/issues)
- Start a [discussion](https://github.com/YOUR-USERNAME/iac-cloud-security/discussions)
- Contact maintainers

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

Thank you for contributing! 🚀
